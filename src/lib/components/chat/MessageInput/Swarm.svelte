<script lang="ts">
    import { getContext } from 'svelte';
    import type { Writable } from 'svelte/store';
    import Dropdown from '$lib/components/common/Dropdown.svelte';
    import { getChatContext } from '$lib/components/chat/context';
    import { FREE_LLM_CATALOG } from '$lib/utils/freeLlm.js';

    export let primary: string;
    export let disabled = false;
    export let select: (id: string) => void;
    const { models } = getChatContext();
    const swarm = getContext<Writable<{members: string[], pony: boolean}>>('owui-swarm');
    const roles = ['Аналитик', 'Критик', 'Проверяющий'];
    let show = false;
    $: free = FREE_LLM_CATALOG.models.map((m, i) => ({
        id: 'FreeLLM.' + m.id, name: m.name, role: roles[i]
    })).filter(m => $models.some(row => row.id === m.id && !row.info?.meta?.hidden));
    $: local = $models.filter(m => !m.pipe && !m.direct && !m.info?.meta?.hidden &&
        /^(strata\.|koboldcpp\/|local\.|llamacpp\/)/i.test(m.info?.base_model_id || m.id));
    function toggle(id: string, localAgent = false) {
        if ($swarm.members.includes(id)) {
            $swarm.members = $swarm.members.filter(m => m !== id);
        } else {
            const keep = $swarm.members.filter(m => !localAgent || m.startsWith('FreeLLM.'));
            $swarm.members = [...keep, id];
        }
    }
</script>

{#if swarm}
    <Dropdown bind:show align="end" side="top" visualViewportAware>
        <button type="button" data-swarm aria-label="Рой" aria-expanded={show}
            class="flex h-8 shrink-0 items-center gap-1 rounded-lg px-2 text-[13px] hover:bg-gray-100 dark:hover:bg-gray-800"
            class:text-emerald-600={$swarm.members.length > 0}>
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true">
                <path d="M10.5 8 6 16m12 0-4.5-8M8 18h8"/><circle cx="12" cy="5" r="3"/><circle cx="5" cy="18" r="3"/><circle cx="19" cy="18" r="3"/>
            </svg>
            Рой{#if $swarm.members.length} · {$swarm.members.length}{/if}
        </button>
        <div slot="content" class="max-h-[70dvh] w-80 max-w-[90vw] overflow-y-auto rounded-xl border border-gray-200 bg-white p-3 text-sm shadow-xl dark:border-gray-700 dark:bg-gray-900">
            <label class="flex items-center gap-2 pb-2">
                <input type="checkbox" bind:checked={$swarm.pony} disabled={disabled}/>
                Ponytail <span class="text-xs text-gray-500">во всех режимах</span>
            </label>
            <div class="border-t border-gray-200 pt-2 font-medium dark:border-gray-700">Участники роя</div>
            <p class="my-2 text-xs text-gray-500 dark:text-gray-400">
                Агентам уходит текст текущего сообщения без истории и файлов. Основная модель собирает ответ. При её лимите ответит выбранный агент.
                У Kilo общий лимит. Провайдеры могут сохранять запросы для обучения.
            </p>
            {#if !primary}<p class="text-xs">Выберите одну основную модель.</p>{/if}
            {#each [...free, ...local.map(m => ({id:m.id,name:m.name || m.id,role:'Локальный эксперт'}))] as item (item.id)}
                <div class="flex items-center gap-1 rounded-lg py-1 hover:bg-gray-50 dark:hover:bg-gray-800">
                    <label class="flex min-w-0 flex-1 items-center gap-2 p-1">
                        <input type="checkbox" checked={$swarm.members.includes(item.id)}
                            disabled={disabled || !primary || primary === item.id} on:change={() => toggle(item.id, !item.id.startsWith('FreeLLM.'))}/>
                        <span class="min-w-0"><span class="block truncate text-xs" title={item.name}>{item.name}</span>
                            <span class="text-xs text-gray-500">{primary === item.id ? 'Координатор' : item.role}</span></span>
                    </label>
                    {#if primary !== item.id}
                        <button type="button" class="rounded-md px-2 py-1 text-xs hover:underline" disabled={disabled}
                            on:click={() => { select(item.id); }}>Основная</button>
                    {/if}
                </div>
            {/each}
            {#if $swarm.members.length}
                <button type="button" class="mt-2 w-full rounded-lg bg-gray-100 py-2 text-xs dark:bg-gray-800" disabled={disabled}
                    on:click={() => $swarm.members = []}>Выключить рой</button>
            {/if}
        </div>
    </Dropdown>
{/if}
