<script setup lang="ts">
import { computed, ref } from 'vue'

const direction = ref(0)
const cases = [
  { name: '横切坡面', g0: 0.85, g1: 0.20, label: '主风险方向接近重力投影，横切风险最高。' },
  { name: '斜切坡面', g0: 0.40, g1: 0.20, label: '主方向投影降低，风险处于中间水平。' },
  { name: '沿坡方向', g0: 0.20, g1: 0.20, label: '两个投影都较小，这组示意数据下风险最低。' },
]
const current = computed(() => cases[direction.value])

// 页面中的数值严格复用正文公式；预设投影仅用于解释因果关系，不冒充真实点云 PCA 输出。
const risk = computed(() => {
  const raw = 0.8 * current.value.g0 + 0.2 * current.value.g1
  return raw < 0.1 ? 0 : raw
})
</script>

<template>
  <section class="course-lab" aria-labelledby="risk-explorer-title">
    <div class="lab-heading"><div><h3 id="risk-explorer-title">机制示意：候选边方向怎样改变风险投影？</h3><p>切换候选边方向，观察同一条公式如何把两个主方向投影融合成风险权重。</p></div><span class="lab-badge lab-badge--demo">机制示意 · 公式真实计算</span></div>
    <div class="lab-controls" role="group" aria-label="选择机器人进入坡面的方向">
      <label v-for="(item, index) in cases" :key="item.name" class="direction-button"><input v-model="direction" type="radio" :value="index" /> <span>{{ item.name }}</span></label>
    </div>
    <div class="lab-stats" aria-live="polite"><div class="lab-stat"><small>投影输入</small><strong>g₀={{ current.g0.toFixed(2) }} · g₁={{ current.g1.toFixed(2) }}</strong></div><div class="lab-stat"><small>公式计算</small><strong>0.8×{{ current.g0.toFixed(2) }} + 0.2×{{ current.g1.toFixed(2) }}</strong></div><div class="lab-stat"><small>当前风险权重 w</small><strong>{{ risk.toFixed(2) }}</strong></div></div>
    <div class="svg-wrap risk-desktop" role="img" aria-label="局部坡面椭圆窗口和不同方向的风险示意图">
      <svg viewBox="0 0 760 250" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <marker id="trg-risk-explorer-pca-arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="var(--course-success)"/></marker>
          <marker id="trg-risk-explorer-danger-arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="var(--course-error)"/></marker>
          <marker id="trg-risk-explorer-warning-arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="var(--course-warning)"/></marker>
        </defs>
        <path d="M34 208 C155 168, 228 198, 334 142 S537 69, 726 96" fill="none" stroke="#6b7fea" stroke-width="3"/>
        <ellipse cx="365" cy="139" rx="126" ry="55" fill="var(--vp-c-brand-soft)" stroke="var(--vp-c-brand-1)" stroke-width="2" stroke-dasharray="7 5" transform="rotate(-18 365 139)"/>
        <text x="365" y="62" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="13">局部椭圆区域：收集邻域高程点</text>
        <line x1="250" y1="176" x2="485" y2="102" stroke="var(--course-success)" stroke-width="4" marker-end="url(#trg-risk-explorer-pca-arrow)"/>
        <text x="490" y="103" fill="var(--course-success)" font-size="12">PCA 主方向</text>
        <line x1="365" y1="139" :x2="365 + (direction === 0 ? 92 : direction === 1 ? 50 : 35)" :y2="139 + (direction === 0 ? 70 : direction === 1 ? -42 : 42)" :stroke="risk > .5 ? 'var(--course-error)' : 'var(--course-warning)'" stroke-width="5" :marker-end="risk > .5 ? 'url(#trg-risk-explorer-danger-arrow)' : 'url(#trg-risk-explorer-warning-arrow)'"/>
        <text x="365" y="229" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="13">进入方向 → 风险不是“这块地危险/不危险”的单一标签</text>
      </svg>
    </div>
    <div class="risk-mobile" role="img" :aria-label="`手机布局：椭圆点云经过PCA得到投影，再按当前${current.name}计算风险${risk.toFixed(2)}`">
      <div class="risk-mobile__step"><small>输入</small><strong>边附近的椭圆点云</strong><span>收集候选连接周围的 x、y、z 高程点</span></div>
      <b aria-hidden="true">↓</b>
      <div class="risk-mobile__step"><small>主方向投影</small><strong>g₀={{ current.g0.toFixed(2) }} · g₁={{ current.g1.toFixed(2) }}</strong><span>PCA 方向相对重力的垂直分量</span></div>
      <b aria-hidden="true">↓</b>
      <div class="risk-mobile__step risk-mobile__result"><small>{{ current.name }}</small><strong>w={{ risk.toFixed(2) }}</strong><span>0.8g₀ + 0.2g₁</span></div>
    </div>
    <p class="diagram-note"><b>当前结论：</b>{{ current.label }} 这里的 g₀、g₁ 是教学预设；公式计算是真实的，但真实系统必须先从椭圆点云做 PCA 才能得到它们。反向走同一条已连接边时，当前开源实现仍使用相同边权。</p>
  </section>
</template>

<style scoped>
.direction-button { display: flex; align-items: center; gap: 7px; min-height: 38px; padding: 8px 10px; border: 1px solid var(--vp-c-divider); border-radius: 9px; color: var(--vp-c-text-2); cursor: pointer; }
.direction-button:has(input:checked) { border-color: var(--vp-c-brand-1); color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft); }
.direction-button input { accent-color: var(--vp-c-brand-1); }
.risk-mobile { display: none; }
@media (max-width: 720px) {
  /* 手机端改成纵向因果链，避免把带文字的横向 SVG 整体缩到无法阅读。 */
  .risk-desktop { display: none; }
  .risk-mobile { display: grid; gap: 7px; margin: 14px 0; text-align: center; }
  .risk-mobile > b { color: var(--vp-c-brand-1); font-size: 1.2rem; line-height: 1; }
  .risk-mobile__step { display: grid; gap: 4px; padding: 12px; border: 1px solid var(--vp-c-divider); border-radius: 11px; background: var(--vp-c-bg); }
  .risk-mobile__step small { color: var(--vp-c-brand-1); font-weight: 700; }
  .risk-mobile__step span { color: var(--vp-c-text-2); font-size: .84rem; }
  .risk-mobile__result { border-color: var(--course-warning); }
}
</style>
