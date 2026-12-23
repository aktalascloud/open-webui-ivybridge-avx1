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
            <label class="flex items-center gap-2 px-1 pb-2">
                <input class="size-4 shrink-0" type="checkbox" bind:checked={$swarm.pony} disabled={disabled}/>
                Ponytail <span class="text-xs text-gray-500">во всех режимах</span>
            </label>
            <div class="border-t border-gray-200 pt-2 font-medium dark:border-gray-700">Участники роя</div>
            <p class="my-2 text-xs text-gray-500 dark:text-gray-400">
                Агентам уходит текст текущего сообщения без истории и файлов. Основная модель собирает ответ. При её лимите ответит выбранный агент.
                У Kilo общий лимит. Провайдеры могут сохранять запросы для обучения.
            </p>
            {#if !primary}
                <p class="text-xs">Выберите одну основную модель.</p>
            {:else if local.filter(m => m.id !== primary).length > 1}
                <p class="text-xs text-gray-500">Можно выбрать одного локального эксперта.</p>
            {/if}
            {#each [...free, ...local.map(m => ({id:m.id,name:m.name || m.id,role:'Локальный эксперт'}))] as item (item.id)}
                {#if primary === item.id}
                    <div data-swarm-primary class="flex items-center gap-2 rounded-lg bg-emerald-50 p-1.5 pl-1 dark:bg-emerald-950/40">
                        <svg class="size-4 shrink-0 text-emerald-600 dark:text-emerald-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true">
                            <path d="m3 6 5 5 4-7 4 7 5-5-2 11H5L3 6Zm2 14h14"/>
                        </svg>
                        <div class="min-w-0">
                            <div class="truncate text-xs font-medium" title={item.name}>{item.name}</div>
                            <div class="text-xs text-emerald-700 dark:text-emerald-400">Координатор · уже участвует</div>
                        </div>
                    </div>
                {:else}
                    <div class="flex items-center gap-1 rounded-lg py-1 hover:bg-gray-50 dark:hover:bg-gray-800">
                        <label class="flex min-w-0 flex-1 cursor-pointer items-center gap-2 p-1">
                            <input class="size-4 shrink-0" type="checkbox" checked={$swarm.members.includes(item.id)}
                                disabled={disabled || !primary} on:change={() => toggle(item.id, !item.id.startsWith('FreeLLM.'))}/>
                            <span class="min-w-0"><span class="block truncate text-xs" title={item.name}>{item.name}</span>
                                <span class="text-xs text-gray-500">{item.role}</span></span>
                        </label>
                        <button type="button" class="shrink-0 rounded-md px-2 py-1 text-xs hover:underline" disabled={disabled}
                            on:click={() => select(item.id)}>Основная</button>
                    </div>
                {/if}
            {/each}
            {#if $swarm.members.length}
                <button type="button" class="mt-2 w-full rounded-lg bg-gray-100 py-2 text-xs dark:bg-gray-800" disabled={disabled}
                    on:click={() => $swarm.members = []}>Выключить рой</button>
            {/if}
        </div>
    </Dropdown>
{/if}
