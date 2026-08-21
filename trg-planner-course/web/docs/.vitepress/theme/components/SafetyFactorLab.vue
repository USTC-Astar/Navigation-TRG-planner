<script setup lang="ts">
import { computed, ref } from 'vue'

const gamma = ref(3)
const edges = [
  { name: 'A：短但横坡', distance: 4, risk: 0.25 },
  { name: 'B：绕行且平稳', distance: 5.4, risk: 0.04 }
]
const costs = computed(() => edges.map(edge => edge.distance * (1 + gamma.value * edge.risk)))
const winner = computed(() => costs.value[0] <= costs.value[1] ? edges[0].name : edges[1].name)
const maxCost = computed(() => Math.max(...costs.value))
// 解两条路径代价相等的方程，避免用拍脑袋阈值解释滑块结果。
const crossoverGamma = (edges[1].distance - edges[0].distance) /
  (edges[0].distance * edges[0].risk - edges[1].distance * edges[1].risk)
const explanation = computed(() => gamma.value < crossoverGamma
  ? `Γ 低于切换点 ${crossoverGamma.toFixed(2)}，距离优势更重要。`
  : `Γ 高于切换点 ${crossoverGamma.toFixed(2)}，低风险绕行开始占优。`)
</script>

<template>
  <section class="course-lab" aria-labelledby="safety-factor-title">
    <div class="lab-heading"><div><h3 id="safety-factor-title">真实计算：安全因子 Γ 怎样改变 A* 的偏好？</h3><p>拖动滑块，让同一组候选边在“最短”和“低风险”之间切换。</p></div><span class="lab-badge lab-badge--real">真实公式计算 · Γ={{ gamma.toFixed(1) }}</span></div>
    <label class="gamma-control">安全因子 Γ：<input v-model.number="gamma" type="range" min="0" max="8" step="0.5" aria-label="安全因子 Gamma" /><output>{{ gamma.toFixed(1) }}</output></label>
    <div class="path-bars" aria-live="polite" aria-label="两条路径风险加权代价对比">
      <div v-for="(edge, index) in edges" :key="edge.name" class="path-row"><div class="path-label"><span>{{ edge.name }}</span><small>d={{ edge.distance }} m · w={{ edge.risk.toFixed(2) }}</small></div><div class="bar-track"><div class="bar-fill" :class="{ safe: index === 1, winner: edge.name === winner }" :style="{ width: `${costs[index] / maxCost * 100}%` }"></div></div><strong>{{ costs[index].toFixed(2) }}</strong></div>
    </div>
    <p class="lab-conclusion"><span class="tag">当前选择</span> {{ winner }}。{{ explanation }}</p>
    <div class="formula-box">边代价 = 距离 d × (1 + Γ × 风险 w)<br />路径 A：4 × (1 + {{ gamma.toFixed(1) }} × 0.25) = {{ costs[0].toFixed(2) }}<br />路径 B：5.4 × (1 + {{ gamma.toFixed(1) }} × 0.04) = {{ costs[1].toFixed(2) }}</div>
  </section>
</template>

<style scoped>
.gamma-control { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 12px; color: var(--vp-c-text-2); }
.gamma-control input { width: 100%; accent-color: var(--vp-c-brand-1); }
.gamma-control output { min-width: 2.5em; color: var(--vp-c-brand-1); font-weight: 700; }
.path-bars { display: grid; gap: 12px; margin: 18px 0; }
.path-row { display: grid; grid-template-columns: 145px 1fr 55px; gap: 10px; align-items: center; }
.path-label { display: grid; gap: 3px; }
.path-label small { color: var(--vp-c-text-2); font-size: .78rem; }
.bar-track { height: 16px; border-radius: 999px; background: var(--vp-c-divider); overflow: hidden; }
.bar-fill { height: 100%; border-radius: inherit; background: var(--course-warning); transition: width .2s ease, background .2s ease; }
.bar-fill.safe { background: var(--course-success); }
.bar-fill.winner { box-shadow: 0 0 0 2px var(--vp-c-brand-1) inset; }
.path-row > strong { text-align: right; color: var(--vp-c-brand-1); }
.lab-conclusion { margin: 0; color: var(--vp-c-text-2); }
@media (max-width: 560px) { .path-row { grid-template-columns: 1fr 60px; } .path-label { grid-column: 1 / -1; } .bar-track { grid-column: 1; } .path-row > strong { grid-column: 2; grid-row: 2; } }
</style>
