<script setup lang="ts">
import { computed, ref } from 'vue'

type StepId = 'node' | 'slope' | 'collision' | 'risk'

const active = ref<StepId>('node')

const steps = [
  { id: 'node' as const, label: '① 节点检查', short: '这里能站吗？' },
  { id: 'slope' as const, label: '② 坡度检查', short: '这一步能爬吗？' },
  { id: 'collision' as const, label: '③ 线段检查', short: '中间会撞吗？' },
  { id: 'risk' as const, label: '④ 风险权重', short: '要付出多少代价？' },
]

// 单独计算当前序号，避免在模板渲染期间重复查找，也让服务端与客户端输出保持一致。
const activeIndex = computed(() => steps.findIndex(step => step.id === active.value) + 1)

const nodeOutliers = ref(3)
const slopeHeight = ref(0.2)
const collisionMode = ref<'safe' | 'step'>('step')
const g0 = ref(0.5)
const g1 = ref(0.1)

const nodeRatio = computed(() => nodeOutliers.value / 20)
const nodeAccepted = computed(() => nodeRatio.value <= 0.1)
const actualSlope = computed(() => Math.atan2(slopeHeight.value, 0.4) * 180 / Math.PI)
const maxSlope = 28.1
const slopeAccepted = computed(() => actualSlope.value <= maxSlope)
const weight = computed(() => {
  const raw = 0.8 * g0.value + 0.2 * g1.value
  return raw < 0.1 ? 0 : raw
})

function format(value: number, digits = 2) {
  return value.toFixed(digits)
}
</script>

<template>
  <section class="edge-checker" aria-labelledby="edge-checker-title">
    <div class="edge-checker__heading">
      <div>
        <p class="eyebrow">交互图解 · 一条候选边的四道闸门</p>
        <h3 id="edge-checker-title">算法不是“看见一条线就连边”</h3>
        <p>把鼠标想成机器人脚下的一块地面：先确认落脚点稳定，再确认坡度可爬，接着检查整条身体通道，最后才估计这条边的风险。</p>
      </div>
      <strong class="edge-checker__result">当前步骤 {{ activeIndex }}/4</strong>
    </div>

    <nav class="checker-tabs" aria-label="候选边检查步骤">
      <button
        v-for="step in steps"
        :key="step.id"
        type="button"
        :class="{ active: active === step.id }"
        :aria-current="active === step.id ? 'step' : undefined"
        @click="active = step.id"
      >
        <span>{{ step.label }}</span><small>{{ step.short }}</small>
      </button>
    </nav>

    <div v-if="active === 'node'" class="checker-panel">
      <div class="terrain-stage">
        <svg viewBox="0 0 760 300" role="img" aria-label="节点检查示意：机器人半径圆内的点云与高度中位数">
          <defs>
            <linearGradient id="trg-edge-node-ground" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#cfe5dd"/><stop offset="1" stop-color="#86b6a5"/></linearGradient>
          </defs>
          <path d="M0 240 Q160 205 300 220 T760 190 V300 H0Z" fill="url(#trg-edge-node-ground)" opacity=".75"/>
          <line x1="180" y1="166" x2="410" y2="166" stroke="var(--course-warning)" stroke-width="3" stroke-dasharray="8 7"/>
          <text x="420" y="171" class="svg-label">高度中位数 z̃</text>
          <circle cx="300" cy="190" r="74" fill="var(--vp-c-brand-soft)" stroke="var(--vp-c-brand-1)" stroke-width="3"/>
          <circle cx="300" cy="190" r="15" fill="var(--vp-c-brand-1)"/>
          <text x="275" y="275" class="svg-label">机器人半径 0.30 m</text>
          <g fill="var(--course-success)">
            <circle cx="253" cy="186" r="5"/><circle cx="270" cy="170" r="5"/><circle cx="287" cy="202" r="5"/><circle cx="315" cy="174" r="5"/><circle cx="337" cy="197" r="5"/><circle cx="347" cy="216" r="5"/><circle cx="265" cy="218" r="5"/><circle cx="324" cy="212" r="5"/><circle cx="298" cy="155" r="5"/>
          </g>
          <g fill="var(--course-error)">
            <circle cx="235" cy="135" r="6"/><circle cx="353" cy="139" r="6"/><circle cx="372" cy="205" r="6"/>
          </g>
          <text x="36" y="50" class="svg-title">邻域内查询到 20 个点</text>
          <text x="36" y="78" class="svg-label">绿色：|z − z̃| ≤ 0.16 m　红色：异常高差点</text>
        </svg>
      </div>
      <div class="checker-grid">
        <label class="checker-control">异常点数量：{{ nodeOutliers }} / 20
          <input v-model.number="nodeOutliers" type="range" min="0" max="8" step="1" aria-label="异常点数量" />
        </label>
        <div class="calculation"><b>计算</b><span>异常比例 = {{ nodeOutliers }} ÷ 20 = {{ format(nodeRatio * 100, 0) }}%</span><span>阈值 = collisionThreshold = 10%</span></div>
        <div :class="['decision', nodeAccepted ? 'decision-pass' : 'decision-reject']"><b>{{ nodeAccepted ? '通过：加入节点' : '拒绝：不生成节点' }}</b><span>{{ nodeAccepted ? '机器人半径内的大多数点落在同一高度带。' : '地面高度分布太散，机器人可能踩到台阶或悬空。' }}</span></div>
      </div>
      <p class="analogy"><b>生活类比：</b>像先用脚在一块地上踩一圈；如果圆圈里大多数地方都是同一层地面，才把它当成一个可靠落脚点。</p>
    </div>

    <div v-else-if="active === 'slope'" class="checker-panel">
      <div class="terrain-stage">
        <svg viewBox="0 0 760 300" role="img" aria-label="坡度检查示意：两节点的高差与水平距离形成坡角">
          <path d="M120 235 L610 80 L610 270 L120 270Z" fill="var(--course-panel)" stroke="var(--vp-c-divider)"/>
          <line x1="145" y1="225" x2="580" y2="92" stroke="var(--vp-c-brand-1)" stroke-width="5"/>
          <circle cx="145" cy="225" r="13" fill="var(--course-success)"/><circle cx="580" cy="92" r="13" fill="var(--course-success)"/>
          <line x1="145" y1="225" x2="580" y2="225" stroke="var(--vp-c-text-2)" stroke-width="2" stroke-dasharray="8 7"/>
          <line x1="580" y1="92" x2="580" y2="225" stroke="var(--course-warning)" stroke-width="3"/>
          <path d="M205 225 A60 60 0 0 0 262 207" fill="none" stroke="var(--course-error)" stroke-width="3"/>
          <text x="180" y="250" class="svg-label">水平距离 Δxy = 0.40 m</text>
          <text x="590" y="160" class="svg-label" transform="rotate(90 590 160)">高差 |Δz| = {{ slopeHeight.toFixed(2) }} m</text>
          <text x="218" y="204" class="svg-label">θ = {{ format(actualSlope, 1) }}°</text>
          <text x="36" y="48" class="svg-title">先看“能不能爬”，不看局部风险细节</text>
        </svg>
      </div>
      <div class="checker-grid">
        <label class="checker-control">高差 |Δz|：{{ slopeHeight.toFixed(2) }} m
          <input v-model.number="slopeHeight" type="range" min="0" max="0.5" step="0.01" aria-label="节点高差" />
        </label>
        <div class="calculation"><b>计算</b><span>θ = atan2(|Δz|, Δxy)</span><span>θ = atan2({{ slopeHeight.toFixed(2) }}, 0.40) = {{ format(actualSlope, 1) }}°</span><span>θmax = atan2(0.16, 0.30) ≈ 28.1°</span></div>
        <div :class="['decision', slopeAccepted ? 'decision-pass' : 'decision-reject']"><b>{{ slopeAccepted ? '通过：坡度门槛满足' : '拒绝：坡度过大' }}</b><span>当前边{{ slopeAccepted ? '还可以进入下一道线段检查。' : '无需继续算 w，直接判为不可达。' }}</span></div>
      </div>
      <p class="analogy"><b>生活类比：</b>像推行李箱上坡：先判断整段斜坡是否超过你能推上去的最大角度，超过了就不会再纠结坡面纹理。</p>
    </div>

    <div v-else-if="active === 'collision'" class="checker-panel">
      <div class="terrain-stage">
        <svg viewBox="0 0 760 300" role="img" aria-label="线段碰撞检查示意：沿候选边按间隔采样机器人占据圆">
          <path :d="collisionMode === 'step' ? 'M80 224 L250 224 L300 175 L340 224 L650 224 L650 280 L80 280Z' : 'M80 224 L650 224 L650 280 L80 280Z'" fill="var(--course-panel)" stroke="var(--vp-c-divider)"/>
          <line x1="120" y1="212" x2="610" y2="212" stroke="var(--vp-c-brand-1)" stroke-width="4"/>
          <circle v-for="(x, i) in [120, 218, 316, 414, 512, 610]" :key="x" :cx="x" cy="212" r="25" fill="var(--vp-c-brand-soft)" stroke="var(--course-error)" stroke-width="2" :opacity="collisionMode === 'step' && i === 2 ? 1 : .78"/>
          <circle cx="120" cy="212" r="8" fill="var(--course-success)"/><circle cx="610" cy="212" r="8" fill="var(--course-success)"/>
          <circle v-if="collisionMode === 'step'" cx="316" cy="212" r="8" fill="var(--course-error)"/>
          <text x="90" y="48" class="svg-title">每隔 robotSize / 2 = 0.15 m 检查一次</text>
          <text x="90" y="78" class="svg-label">两端安全 ≠ 中间安全：中间台阶会让占据圆穿入地形</text>
          <text v-if="collisionMode === 'step'" x="330" y="165" class="svg-label">中间台阶：碰撞</text>
          <text v-else x="330" y="165" class="svg-label">连续平地：通过</text>
        </svg>
      </div>
      <div class="checker-grid">
        <div class="checker-control"><span>切换地形案例</span><div class="segmented"><button type="button" :class="{ selected: collisionMode === 'step' }" @click="collisionMode = 'step'">中间有台阶</button><button type="button" :class="{ selected: collisionMode === 'safe' }" @click="collisionMode = 'safe'">连续平地</button></div></div>
        <div class="calculation"><b>检查</b><span>候选边长度上放置 6 个机器人占据圆</span><span>任一采样圆与异常地形相交 → 整条边拒绝</span></div>
        <div :class="['decision', collisionMode === 'safe' ? 'decision-pass' : 'decision-reject']"><b>{{ collisionMode === 'safe' ? '通过：整条通道无碰撞' : '拒绝：中间采样点碰撞' }}</b><span>{{ collisionMode === 'safe' ? '可以继续计算椭圆邻域风险。' : '不能用“只看两端”偷懒，否则会把台阶当成可穿越。' }}</span></div>
      </div>
      <p class="analogy"><b>生活类比：</b>像让一个圆柱形纸箱沿走廊通过；入口和出口都宽，不代表中间没有柱子。</p>
    </div>

    <div v-else class="checker-panel">
      <div class="terrain-stage">
        <svg viewBox="0 0 760 300" role="img" aria-label="椭圆邻域和方向风险示意：两个节点是椭圆焦点，PCA方向投影到重力向量">
          <ellipse cx="380" cy="160" rx="245" ry="82" fill="var(--vp-c-brand-soft)" stroke="var(--vp-c-brand-1)" stroke-width="3" stroke-dasharray="10 7" transform="rotate(-10 380 160)"/>
          <line x1="160" y1="192" x2="600" y2="126" stroke="var(--vp-c-brand-1)" stroke-width="4"/>
          <circle cx="160" cy="192" r="13" fill="var(--course-success)"/><circle cx="600" cy="126" r="13" fill="var(--course-success)"/>
          <line x1="380" y1="165" x2="380" y2="248" stroke="var(--course-error)" stroke-width="3" marker-end="url(#trg-edge-risk-arrow)"/>
          <line x1="380" y1="165" x2="510" y2="105" stroke="var(--course-warning)" stroke-width="4"/>
          <line x1="380" y1="165" x2="465" y2="214" stroke="var(--course-success)" stroke-width="4"/>
          <text x="395" y="244" class="svg-label">重力 g = (0, 0, −1)</text>
          <text x="515" y="102" class="svg-label">u₀ → g₀</text><text x="470" y="235" class="svg-label">u₁ → g₁</text>
          <text x="290" y="275" class="svg-label">两节点是焦点；椭圆收集边附近点云</text>
          <text x="36" y="48" class="svg-title">PCA 找主方向，再把主方向投影到重力</text>
          <defs><marker id="trg-edge-risk-arrow" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L6,3 z" fill="var(--course-error)"/></marker></defs>
        </svg>
      </div>
      <div class="checker-grid">
        <label class="checker-control">g₀：{{ g0.toFixed(2) }}
          <input v-model.number="g0" type="range" min="0" max="1" step="0.01" aria-label="第一个主方向坡度投影" />
        </label>
        <label class="checker-control">g₁：{{ g1.toFixed(2) }}
          <input v-model.number="g1" type="range" min="0" max="1" step="0.01" aria-label="第二个主方向坡度投影" />
        </label>
        <div class="calculation"><b>计算</b><span>w = 0.8g₀ + 0.2g₁</span><span>w = 0.8×{{ g0.toFixed(2) }} + 0.2×{{ g1.toFixed(2) }} = {{ weight.toFixed(2) }}</span><span>w &lt; 0.1 时，源码把它归零</span></div>
        <div :class="['decision', weight === 0 ? 'decision-pass' : 'decision-warn']"><b>边风险权重 w = {{ weight.toFixed(2) }}</b><span>{{ weight === 0 ? '局部坡度低于噪声门槛，按低风险边处理。' : '这不是碰撞概率，而是进入 A* 代价的几何风险项。' }}</span></div>
      </div>
      <p class="analogy"><b>生活类比：</b>像观察一条山路的“最主要倾斜方向”，再问机器人是顺坡走还是横着切坡；同一片地，走法不同，风险也不同。</p>
    </div>

    <div class="checker-footer"><span>读图顺序：输入 → 图形 → 计算 → 判定</span><span>这四步都通过，边才会进入 A* 的候选集合。</span></div>
  </section>
</template>

<style scoped>
.edge-checker { margin: 1.4rem 0 2rem; padding: 20px; border: 1px solid var(--vp-c-divider); border-radius: 18px; background: var(--vp-c-bg-soft); }
.edge-checker__heading { display: flex; justify-content: space-between; gap: 18px; align-items: flex-start; }
.edge-checker__heading h3, .edge-checker__heading p { margin: 0; }
.edge-checker__heading p:not(.eyebrow) { margin-top: 7px; color: var(--vp-c-text-2); }
.eyebrow { margin: 0 0 6px !important; color: var(--vp-c-brand-1); font-size: .78rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
.edge-checker__result { color: var(--vp-c-brand-1); white-space: nowrap; }
.checker-tabs { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin: 18px 0 14px; }
.checker-tabs button { min-height: 58px; padding: 9px 10px; text-align: left; border: 1px solid var(--vp-c-divider); border-radius: 11px; background: var(--vp-c-bg); color: var(--vp-c-text-1); cursor: pointer; }
.checker-tabs button.active { border-color: var(--vp-c-brand-1); box-shadow: 0 0 0 2px var(--vp-c-brand-soft); }
.checker-tabs span, .checker-tabs small { display: block; }
.checker-tabs small { margin-top: 4px; color: var(--vp-c-text-2); }
.checker-panel { display: grid; gap: 14px; }
.terrain-stage { overflow: hidden; border: 1px solid var(--vp-c-divider); border-radius: 13px; background: var(--vp-c-bg); }
.terrain-stage svg { display: block; width: 100%; height: auto; }
.svg-title { fill: var(--vp-c-text-1); font-size: 18px; font-weight: 700; }
.svg-label { fill: var(--vp-c-text-2); font-size: 15px; }
.checker-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; align-items: stretch; }
.checker-control, .calculation, .decision { display: grid; gap: 7px; padding: 12px; border: 1px solid var(--vp-c-divider); border-radius: 11px; background: var(--vp-c-bg); color: var(--vp-c-text-2); font-size: .9rem; }
.checker-control input[type=range] { width: 100%; accent-color: var(--vp-c-brand-1); }
.calculation b, .decision b { color: var(--vp-c-text-1); }
.calculation span { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: .83rem; }
.decision { border-left: 4px solid var(--course-warning); }
.decision-pass { border-left-color: var(--course-success); }
.decision-reject { border-left-color: var(--course-error); }
.decision-warn { border-left-color: var(--course-warning); }
.decision span { color: var(--vp-c-text-2); }
.analogy { margin: 0; padding: 11px 13px; border-left: 4px solid var(--course-teal); background: var(--vp-c-bg); color: var(--vp-c-text-2); }
.segmented { display: flex; flex-wrap: wrap; gap: 7px; }
.segmented button { padding: 7px 10px; border: 1px solid var(--vp-c-divider); border-radius: 8px; background: var(--vp-c-bg-soft); color: var(--vp-c-text-1); cursor: pointer; }
.segmented button.selected { border-color: var(--vp-c-brand-1); background: var(--vp-c-brand-soft); }
.checker-footer { display: flex; justify-content: space-between; gap: 12px; padding-top: 4px; color: var(--vp-c-text-2); font-size: .84rem; }
@media (max-width: 720px) {
  .edge-checker { padding: 14px; }
  .edge-checker__heading { display: block; }
  .edge-checker__result { display: block; margin-top: 8px; }
  .checker-tabs { grid-template-columns: repeat(2, 1fr); }
  .checker-grid { grid-template-columns: 1fr; }
  .svg-title { font-size: 16px; }
  .svg-label { font-size: 13px; }
  .checker-footer { display: grid; gap: 4px; }
}
@media (prefers-reduced-motion: reduce) { .edge-checker * { scroll-behavior: auto !important; transition: none !important; } }
</style>
