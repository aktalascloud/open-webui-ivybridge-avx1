import {test} from 'node:test';
import assert from 'node:assert/strict';
import {freeLlmPreset,FREE_LLM_CATALOG} from '../src/lib/utils/freeLlm.js';

test('one anonymous preset exposes the five reviewed models without changing the catalog',()=>{
 const preset=freeLlmPreset();
 assert.equal(preset.key,'');assert.equal(preset.auth_type,'none');
 assert.equal(preset.forward_cookies,false);assert.deepEqual(preset.headers,{});
 assert.equal(preset.provider,'freellm');assert.equal(preset.prefix_id,'FreeLLM');
 assert.equal(preset.model_ids.length,5);assert.equal(FREE_LLM_CATALOG.hourly_requests_per_ip,200);
 assert.equal(new Set(preset.model_ids).size,5);
 preset.model_ids.length=0;assert.equal(freeLlmPreset().model_ids.length,5);
 assert.deepEqual(FREE_LLM_CATALOG.models.map(m=>m.aa_rank),[1,2,null,null,null]);
 assert.deepEqual(FREE_LLM_CATALOG.models.map(m=>m.aa_score),[23,15,null,null,null]);
});
