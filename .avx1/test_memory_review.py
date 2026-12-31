"""Memory loop with isolated SQLite, a synthetic reviewer and no vector service."""
import asyncio
import importlib.util
import json
from pathlib import Path
import sys
from types import SimpleNamespace as NS
from unittest.mock import patch

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

ROOT = Path(__file__).resolve().parents[1] / 'backend/open_webui'


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


class Base(DeclarativeBase):
    pass


async def test():
    engine = create_async_engine('sqlite+aiosqlite://')
    session = async_sessionmaker(engine, expire_on_commit=False)
    config = {'memories.enable': True, 'memories.review_interval_turns': 10}
    done = asyncio.Event()
    operations = []

    async def get_many(*keys):
        return config

    async def generate(*args, **kwargs):
        return {'choices': [{'message': {'content': json.dumps({'operations': operations})}}]}

    async def write(request, form, user):
        await models.Memories.apply_memory_operations(user.id, form.operations)
        done.set()

    mocks = {
        'open_webui.internal.db': NS(Base=Base, get_async_db_context=lambda db: session()),
        'open_webui.models.config': NS(Config=NS(get_many=get_many)),
        'open_webui.utils.chat_id': load('utils/chat_id'),
        'open_webui.utils.misc': NS(get_content_from_message=lambda m: m.get('content'),
                                    get_last_user_message_item=lambda items: items[-1]),
        'open_webui.utils.chat': NS(generate_chat_completion=generate),
        'open_webui.utils.access_control': NS(has_permission=None),
        'open_webui.utils.json_codec': NS(JSONCodec=json),
        'open_webui.routers.memories': NS(UpdateMemoriesForm=NS, update_memories=write),
    }
    with patch.dict(sys.modules, mocks):
        models = load('models/memories')
        sys.modules['open_webui.models.memories'] = models
        memory = load('utils/memory')
        rows = [NS(id=str(i), path='notes', type='context', content='item', updated_at=i) for i in range(110)]
        rows[0].path, rows[0].content = 'experience/solutions', 'SQLite transaction'
        rows[1].path = 'projects/archive'
        selected = memory._review_rows(rows, 'SQLite archive')
        assert len({row.id for row in selected}) == 80
        assert all(rows[i] in selected for i in (0, 1, 109))
        assert rows[2] not in selected

        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

        user = NS(id='fixture', role='admin', settings=NS(ui={'memoryAutoLearn': True}))
        messages = [{'role': 'user', 'content': 'Предпочитаю короткие ответы'}]
        model = {'id': 'local'}
        args = dict(request=None, user=user, metadata={'chat_id':'saved','features':{'memory':True}},
                    form_data={}, assistant_message={'content':'OK'}, messages=messages, model=model)
        operations.append(dict(action='add', type='user', content='short'))
        await memory.review_memory_after_turn(**args)
        await asyncio.wait_for(done.wait(), 5)
        item, = await models.Memories.get_memories_by_user_id(user.id)
        assert 'short' in await memory.recall_memories(None, messages, user, model)
        assert not memory.review_due(messages * 2, 10, False)
        assert memory.review_due(messages * 10, 10, False)
        done.clear()
        messages.append({'role': 'user', 'content': 'Исправь: предпочитаю развёрнутые ответы'})
        operations[:] = [dict(action='replace', id=item.id, type='user', content='long'),
                         dict(action='remove', id=item.id)]
        await memory.review_memory_after_turn(**args)
        await asyncio.wait_for(done.wait(), 5)
        updated, = await models.Memories.get_memories_by_user_id(user.id)
        assert updated.id == item.id and updated.content == 'long'
        assert not await models.Memories.get_memories_by_user_id('other')
        assert memory.review_due([dict(role='user', content='ok')] * 2, 10, True)
        for outcome, key in [(1, 'mistakes'), (0, 'solutions')]:
            done.clear()
            messages.append(dict(role='user', content='Проверка SQLite'))
            args['assistant_message']['output'] = [dict(type='function_call_output',
                output=[dict(text=json.dumps({'exit_code':outcome}))])]
            operations[:] = [dict(action='add', type='context', path='experience/'+key,
                                  content='SQLite check '+key)]
            await memory.review_memory_after_turn(**args)
            await asyncio.wait_for(done.wait(), 5)
        other_chat = [dict(role='user', content='SQLite setup')]
        recalled = await memory.recall_memories(None, other_chat, user, model)
        assert 'SQLite check mistakes' in recalled and 'SQLite check solutions' in recalled
        assert 'SQLite check' not in await memory.recall_memories(None, [dict(role='user',content='garden')], user, model)
        lesson = dict(type='context',path='experience/solutions',evidence='заработало')
        assert memory.lesson_supported(lesson, 'Теперь заработало!', set())
        assert not memory.lesson_supported(lesson, 'Повтори', set())
        assert not memory.lesson_supported(dict(lesson,evidence='не работает'), 'не работает', set())
        done.clear()
        for blocked in [{'id':'FreeLLM.test'}, {'id':'alias','info':{'base_model_id':'FreeLLM.test'}}]:
            assert not await memory.recall_memories(None, messages, user, blocked)
            await memory.review_memory_after_turn(**{**args, 'model':blocked})
        await memory.review_memory_after_turn(**{**args, 'metadata':{'features':{'memory':True},'chat_id':'temporary:t'}})
        await memory.review_memory_after_turn(**{**args, 'messages':[dict(role='user',user_id='other',content='other')]})
        user.settings.ui['memoryAutoLearn'] = False
        await memory.review_memory_after_turn(**args)
        await asyncio.sleep(0.05)
        assert not done.is_set()
        # A mixed local/remote chat must not replay memory tool data or stored summaries.
        marker = 'PRIVATE Alice /home/sample sk-synthetic000001'
        raw = [
            dict(role='user', content='SQLite FTS <memory_context>' + marker),
            dict(role='assistant', output=[dict(name='recall_memories',call_id='x')], content=marker),
            dict(role='tool', tool_call_id='x', content=marker),
            dict(role='assistant', tool_calls=[dict(id='y',function=dict(name='list_memories'))]),
            dict(role='tool', tool_call_id='y', content=marker),
            dict(role='user', content='next', contextSummary=marker),
        ]
        clean = memory.external_history(raw)
        assert marker not in str(clean) and len(clean) == 2 and marker in str(raw)
        row = NS(type='user',path='personal',content='SQLite FTS ' + marker,meta={'created_by':'background_review'})
        assert not memory.anonymous_checks('SQLite FTS', [row])
        row.type, row.path = 'context', 'experience/solutions'
        hint = memory.anonymous_checks('SQLite FTS', [row])
        assert hint and marker not in hint and 'SQLite' not in hint
        assert not memory.anonymous_checks('garden', [row])

        # A remote reply and agent notes go to the loopback reviewer, never the chat provider.
        user.settings.ui['memoryAutoLearn'] = True
        local_calls = []
        async def reviewer(request, user, messages):
            local_calls.append(messages)
            return {'choices':[{'message':{'content':json.dumps({'operations':[
                dict(action='add', type='user', content=marker),
                dict(action='add', type='context', path='experience/solutions', content='FTS verified'),
            ]})}}]}
        args.update(model={'id':'FreeLLM.test'},metadata={'chat_id':'first','features':{'memory':False},
                    'local_review_only':True,'swarm_reports':{'Critic':'check FTS'}})
        done.clear()
        with patch.object(memory,'local_review',reviewer):
            await memory.review_memory_after_turn(**args)
            await asyncio.wait_for(done.wait(),5)
        assert 'check FTS' in str(local_calls) and 'assistant_final' in str(local_calls)
        stored = await models.Memories.get_memories_by_user_id(user.id)
        assert 'FTS verified' in str(stored) and marker not in str(stored)

        async def conn(idx):
            return endpoints[idx], '', {'prefix_id':'local'}
        endpoints = ['http://127.0.0.1:8081/v1', 'https://cloud.invalid/v1', 'http://127.0.0.1@cloud.invalid/v1']
        sys.modules['open_webui.routers.openai'] = NS(get_openai_connection=conn)
        sys.modules['open_webui.utils.model_ids'] = load('utils/model_ids')
        entry = {'urlIdx':0}
        stub = NS(MODELS={'main':{'info':{'base_model_id':'local.test'}}},OPENAI_MODELS={'local.test':entry})
        req = NS(app=NS(state=stub))
        assert (await memory.loopback_route(req,'main'))[-1] == 'test'
        for i in (1,2):
            entry['urlIdx'] = i
            assert await memory.loopback_route(req,'main') is None
    await engine.dispose()


if __name__ == '__main__':
    asyncio.run(test())
    print('MEMORY_SQLITE_RECALL_CORRECTION_ISOLATION_OK')
