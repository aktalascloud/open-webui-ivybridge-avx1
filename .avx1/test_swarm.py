"""Offline, synthetic swarm scheduling and privacy checks."""
import asyncio
import importlib.util
from pathlib import Path
from types import SimpleNamespace
import sys
import unittest
from unittest.mock import AsyncMock, patch

from fastapi import HTTPException, Request

ROOT = Path(__file__).resolve().parents[1]
def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT/'backend/open_webui/utils'/f'{name}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

with patch.dict(sys.modules, {'open_webui.utils.free_llm': module('free_llm')}):
    swarm = module('swarm')

def answer(text):
    return {'choices':[{'message':{'content':text}}]}

class SwarmTests(unittest.IsolatedAsyncioTestCase):
    async def test_quota_handoff(self):
        one, two, three, *_ = swarm.ROLES
        status = AsyncMock()
        ask = AsyncMock(side_effect=[HTTPException(429), answer('check'), answer('final')])
        finish = AsyncMock(return_value=SimpleNamespace(status_code=429))
        result = await swarm.consult(one, [two, three], ask, finish, status)
        finish.assert_awaited_once_with({'Проверяющий':'check'}, ['Критик'])
        self.assertEqual(result['selected_model_id'], three)
        self.assertEqual(ask.await_args.args, (three,'Координатор','check'))
        self.assertEqual(ask.await_count, 3)

    async def test_exhaustion_and_cancel(self):
        with self.assertRaises(HTTPException) as err:
            await swarm.consult('local',list(swarm.ROLES),AsyncMock(side_effect=HTTPException(429)),
                                AsyncMock(side_effect=HTTPException(429)),AsyncMock())
        self.assertEqual(err.exception.status_code,429)
        with self.assertRaises(asyncio.CancelledError):
            await swarm.consult('local',list(swarm.ROLES),AsyncMock(side_effect=asyncio.CancelledError),
                                AsyncMock(),AsyncMock())

    async def test_minimal_agent_request(self):
        main, agent, *_ = swarm.ROLES
        request = Request({'type':'http','headers':[(b'cookie',b'private')],'state':{'metadata':{'files':['private']}}})
        body = dict(model=main, messages=[dict(role='user',content='private history')])
        handler = AsyncMock(side_effect=[answer('review'),answer('final')])
        misc = SimpleNamespace(add_or_update_user_message=lambda content, messages: messages+[dict(content=content)])
        with patch.dict(sys.modules,{'open_webui.utils.misc':misc}), patch.object(swarm,'validate_member',AsyncMock()):
            await swarm.complete(request,body,None,{},[agent],'current',True,handler,AsyncMock())
            for ids in ([main],[agent,agent],['qwen4-main'],['koboldcpp/NeoHorse'],['local.one','local.two']):
                with self.assertRaises(HTTPException):
                    await swarm.complete(request,body,None,{},ids,'current',False,handler,AsyncMock())
            local = dict(model='qwen4-main',messages=[dict(role='user',content='private history')])
            dispatch = AsyncMock(return_value=answer('done'))
            await swarm.complete(request,local,None,{},list(swarm.ROLES),'current',True,dispatch,AsyncMock())
            sent = [call.args[1] for call in dispatch.await_args_list]
            self.assertEqual([data['model'] for data in sent], [*swarm.ROLES, 'qwen4-main'])
            self.assertTrue(all('private history' not in str(data) for data in sent[:-1]))
            self.assertIn('private history', str(sent[-1]))
        self.assertEqual(len(set(swarm.ROLES.values())),5)
        self.assertEqual(set(swarm.TASKS),set(swarm.ROLES.values()))
        child,payload,_ = handler.await_args_list[0].args
        self.assertFalse(child.headers)
        self.assertFalse(child.scope['state'])
        self.assertNotIn('private',str(payload))
        self.assertIn('current',str(payload))
        self.assertIn(swarm.CATALOG['master_prompt'], payload['messages'][0]['content'])
        self.assertIn('simplest complete solution',str(payload))
        self.assertIn('review',str(body['messages']))

if __name__ == '__main__':
    unittest.main()
