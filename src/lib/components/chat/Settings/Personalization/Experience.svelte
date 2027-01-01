<script lang="ts">
	import { WEBUI_API_BASE_URL } from '$lib/constants';
	import { toast } from 'svelte-sonner';

	let items: any[] = [];
	
	let busy = false;
	let filter = '';
	const labels = { MEMORY:'Знания', ERRORS:'Ошибки', DECISIONS:'Решения', SOLUTIONS:'Проверки', SKILLS:'Навыки', GOALS:'Цели' };
	async function update(action = 'list', item?: any) {
		if (busy) return;
		let text;
		if (action === 'edit') {
			text = window.prompt('Исправьте запись опыта', item.body);
			if (!text || text === item.body) return;
		}
		if (action === 'delete' && !window.confirm('Удалить запись?')) return;
		if (action === 'clear' && !window.confirm('Очистить весь опыт и подтверждения навыков во всех проектах?')) return;
		busy = true;
		try {
			const response = await fetch(WEBUI_API_BASE_URL + '/memories/experience', {
				method:'POST',
				headers:{ 'Content-Type':'application/json', authorization:'Bearer '+localStorage.token },
				body:JSON.stringify({action, item_id:item?.id, text})
			});
			if (!response.ok) throw new Error();
			items = await response.json();
		} catch {
			toast.error('Не удалось обработать опыт. Проверьте доступ и текст записи.');
		} finally { busy = false; }
	}
</script>

<details class="my-3 text-sm" on:toggle={(e) => { if (e.currentTarget.open) update(); else items = []; }}>
	<summary class="cursor-pointer font-medium">Опыт и навыки проектов</summary>
	<div class="flex items-center gap-2 py-2">
		<input class="min-w-0 flex-1 bg-transparent" placeholder="Поиск по опыту" bind:value={filter} />
		<button type="button" disabled={busy} on:click={() => update()}>Обновить</button>
		<button type="button" disabled={busy} class="text-red-500" on:click={() => update('clear')}>Очистить опыт</button>
	</div>
	<div class="max-h-64 overflow-y-auto">
		{#each items.filter((r) => (r.body+' '+r.project+' '+labels[r.kind]).toLowerCase().includes(filter.toLowerCase())) as r (r.id)}
			<div class="border-t py-2 dark:border-gray-800">
				<div class="flex flex-wrap gap-2 text-xs text-gray-500">
					<span class="flex-1">{r.project} · {labels[r.kind]} · {new Date(r.updated*1000).toLocaleDateString()}{r.queued ? ' · наблюдение' : ''}</span>
					<button type="button" disabled={busy} on:click={() => update('edit',r)}>Изменить</button>
					<button type="button" disabled={busy} on:click={() => update('delete',r)}>Удалить</button>
				</div>
				<div class="break-words">{r.body}</div>
			</div>
		{:else}
			<p class="text-xs text-gray-500">{busy ? 'Загрузка…' : 'Нет записей'}</p>
		{/each}
	</div>
</details>
