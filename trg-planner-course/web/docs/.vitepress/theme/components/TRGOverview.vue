<template>
  <figure class="concept-diagram course-lab">
    <figcaption><strong>入门图解：TRG 把“地图上的地面”变成“可走的风险图”</strong></figcaption>
    <div class="svg-wrap overview-desktop" role="img" aria-label="TRG从点云到风险图再到规划路径的流程图">
      <svg viewBox="0 0 860 315" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <marker id="trg-overview-arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="currentColor"/></marker>
        </defs>
        <rect x="18" y="80" width="186" height="144" rx="16" fill="var(--vp-c-bg)" stroke="var(--vp-c-divider)"/>
        <text x="111" y="108" text-anchor="middle" fill="currentColor" font-weight="700">输入：局部点云</text>
        <text x="111" y="130" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="13">x, y, z 高程采样</text>
        <path d="M48 185 C75 150, 94 200, 123 166 S174 152, 190 184" fill="none" stroke="#6b7fea" stroke-width="5"/>
        <circle cx="61" cy="177" r="4" fill="#6b7fea"/><circle cx="86" cy="184" r="4" fill="#6b7fea"/><circle cx="111" cy="170" r="4" fill="#6b7fea"/><circle cx="145" cy="174" r="4" fill="#6b7fea"/><circle cx="172" cy="165" r="4" fill="#6b7fea"/>
        <path d="M204 152 H255" stroke="currentColor" stroke-width="2" marker-end="url(#trg-overview-arrow)"/>
        <rect x="262" y="48" width="230" height="208" rx="16" fill="var(--vp-c-bg)" stroke="var(--vp-c-brand-1)" stroke-width="2"/>
        <text x="377" y="77" text-anchor="middle" fill="currentColor" font-weight="700">TRG 构建</text>
        <text x="377" y="99" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="13">只扩张当前可达的局部图</text>
        <g stroke="#16845b" stroke-width="2"><line x1="315" y1="151" x2="377" y2="118"/><line x1="315" y1="151" x2="377" y2="184"/><line x1="377" y1="118" x2="439" y2="151"/><line x1="377" y1="184" x2="439" y2="151"/></g>
        <g fill="#16845b"><circle cx="315" cy="151" r="13"/><circle cx="377" cy="118" r="13"/><circle cx="377" cy="184" r="13"/><circle cx="439" cy="151" r="13"/></g>
        <g fill="#fff" font-size="11" text-anchor="middle"><text x="315" y="155">起点</text><text x="377" y="122">稳</text><text x="377" y="188">坡</text><text x="439" y="155">目标</text></g>
        <text x="377" y="224" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="12">节点：稳定性 + 可达性</text>
        <text x="377" y="242" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="12">边：距离 + 方向风险</text>
        <path d="M492 152 H543" stroke="currentColor" stroke-width="2" marker-end="url(#trg-overview-arrow)"/>
        <rect x="550" y="80" width="292" height="144" rx="16" fill="var(--vp-c-bg)" stroke="var(--vp-c-divider)"/>
        <text x="696" y="108" text-anchor="middle" fill="currentColor" font-weight="700">输出：风险感知路径</text>
        <text x="696" y="130" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="13">A* 在安全与距离之间取舍</text>
        <path d="M584 184 C626 154, 646 196, 680 164 S741 153, 808 178" fill="none" stroke="#16845b" stroke-width="6"/>
        <circle cx="584" cy="184" r="7" fill="#3158d4"/><circle cx="808" cy="178" r="7" fill="#c66a16"/>
        <text x="584" y="207" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="11">机器人</text><text x="808" y="201" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="11">目标</text>
        <text x="430" y="293" text-anchor="middle" fill="var(--vp-c-text-2)" font-size="13">核心主线：先判断“能不能到”，再判断“哪条更值得走”。</text>
      </svg>
    </div>
    <div class="overview-mobile" role="img" aria-label="手机布局：局部点云输入，经过TRG构建，输出风险感知路径">
      <div class="overview-mobile__card">
        <span class="overview-mobile__icon overview-mobile__points" aria-hidden="true">•••••</span>
        <div><strong>① 输入：局部点云</strong><small>x、y、z 高程采样告诉算法地面长什么样。</small></div>
      </div>
      <span class="overview-mobile__arrow" aria-hidden="true">↓</span>
      <div class="overview-mobile__card overview-mobile__card--focus">
        <span class="overview-mobile__icon overview-mobile__graph" aria-hidden="true">●—●<br />╲╱</span>
        <div><strong>② 构建：可达风险图</strong><small>节点表示稳定落脚点；边保存距离与方向风险。</small></div>
      </div>
      <span class="overview-mobile__arrow" aria-hidden="true">↓</span>
      <div class="overview-mobile__card">
        <span class="overview-mobile__icon overview-mobile__path" aria-hidden="true">●⌁⌁●</span>
        <div><strong>③ 输出：风险感知路径</strong><small>A* 在“路线短”和“地形安全”之间做取舍。</small></div>
      </div>
      <p>核心主线：先判断“能不能到”，再判断“哪条更值得走”。</p>
    </div>
    <div class="mini-legend"><span class="legend-dot"><i style="background:#6b7fea"/>点云/高程输入</span><span class="legend-dot"><i style="background:#16845b"/>可达节点与路径</span><span class="legend-dot"><i style="background:#c66a16"/>风险或目标标记</span></div>
  </figure>
</template>

<style scoped>
.overview-mobile { display: none; }

@media (max-width: 720px) {
  /* 横向总览在手机上会把关键步骤裁掉，因此换成等价的纵向三步图。 */
  .overview-desktop { display: none; }
  .overview-mobile { display: grid; gap: 7px; margin-top: 14px; }
  .overview-mobile__card { display: grid; grid-template-columns: 64px 1fr; gap: 12px; align-items: center; padding: 13px; border: 1px solid var(--vp-c-divider); border-radius: 12px; background: var(--vp-c-bg); }
  .overview-mobile__card--focus { border-color: var(--vp-c-brand-1); box-shadow: 0 0 0 2px var(--vp-c-brand-soft); }
  .overview-mobile__card strong, .overview-mobile__card small { display: block; }
  .overview-mobile__card small { margin-top: 4px; color: var(--vp-c-text-2); line-height: 1.45; }
  .overview-mobile__icon { color: var(--course-success); font-weight: 800; text-align: center; letter-spacing: 2px; }
  .overview-mobile__points { color: #6b7fea; }
  .overview-mobile__graph { line-height: 1.1; }
  .overview-mobile__path { color: var(--course-warning); letter-spacing: 0; }
  .overview-mobile__arrow { color: var(--vp-c-brand-1); font-size: 1.25rem; font-weight: 800; line-height: 1; text-align: center; }
  .overview-mobile > p { margin: 5px 0 0; color: var(--vp-c-text-2); font-size: .86rem; text-align: center; }
}
</style>
