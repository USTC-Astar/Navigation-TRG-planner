<script setup lang="ts">
import { computed, ref } from 'vue'

type QuizQuestion = {
  prompt: string
  options: string[]
  answer: number
  explanation: string
}

const questions: QuizQuestion[] = [
  {
    prompt: 'RViz 中的彩色 TRG 连线主要表示什么？',
    options: ['TSDF 表面网格', '可达节点之间的连接与风险', '相机深度图', '机器人控制指令'],
    answer: 1,
    explanation: 'TRG 连线是图的边，用来表达可达关系和风险；它不是保存表面距离的 TSDF 体素。',
  },
  {
    prompt: '当前开源演示使用先验地形点云时，通常怎样得到 TRG？',
    options: ['直接把每个点当作图节点', '先转换成二维占据栅格', '以机器人附近为根，在点云上运行时扩张构图', '直接加载已经保存好的完整 TRG'],
    answer: 2,
    explanation: '开源版本从先验点云建立空间查询，再从当前位置附近波前扩张；预构建 TRG 的加载函数仍未完整实现。',
  },
  {
    prompt: '一条候选边进入 A* 前，前三道硬门槛是什么？',
    options: ['节点稳定性、坡度、整段碰撞检查', '距离、颜色、规划时间', 'PCA、Γ、启发函数', '定位、控制、制动'],
    answer: 0,
    explanation: '先回答“能不能走”：节点能否站稳、坡度是否可爬、整条通道是否碰撞；通过后才计算软风险 w。',
  },
  {
    prompt: '若计算得到 w = 0.42，最准确的理解是哪一个？',
    options: ['碰撞概率是 42%', '机器人有 42% 概率侧翻', '这条边一定不可达', '这是进入路径代价的几何风险权重'],
    answer: 3,
    explanation: 'w 是由局部几何投影融合出的代价项，不是概率；真正不可达的连接会在硬门槛阶段直接被拒绝。',
  },
]

const selections = ref<Array<number | null>>(questions.map(() => null))
const answeredCount = computed(() => selections.value.filter(value => value !== null).length)
const score = computed(() => selections.value.reduce(
  (total, selected, index) => total + Number(selected === questions[index].answer),
  0,
))

function resetQuiz() {
  selections.value = questions.map(() => null)
}
</script>

<template>
  <section class="chapter-quiz" aria-labelledby="chapter-quiz-title">
    <div class="quiz-heading">
      <div>
        <p class="eyebrow">即时自测 · 选完立刻解释</p>
        <h3 id="chapter-quiz-title">你能把地图、构图、风险和规划串起来吗？</h3>
      </div>
      <strong aria-live="polite">{{ answeredCount }}/{{ questions.length }} 已答 · {{ score }} 分</strong>
    </div>

    <div class="quiz-list">
      <fieldset v-for="(question, questionIndex) in questions" :key="question.prompt" class="quiz-question">
        <legend>{{ questionIndex + 1 }}. {{ question.prompt }}</legend>
        <div class="quiz-options">
          <label
            v-for="(option, optionIndex) in question.options"
            :key="option"
            :class="[
              'quiz-option',
              {
                selected: selections[questionIndex] === optionIndex,
                correct: selections[questionIndex] !== null && optionIndex === question.answer,
                wrong: selections[questionIndex] === optionIndex && optionIndex !== question.answer,
              },
            ]"
          >
            <input v-model="selections[questionIndex]" type="radio" :name="`trg-quiz-${questionIndex}`" :value="optionIndex" />
            <span class="quiz-letter">{{ String.fromCharCode(65 + optionIndex) }}</span>
            <span>{{ option }}</span>
            <b v-if="selections[questionIndex] !== null && optionIndex === question.answer" aria-label="正确答案">✓</b>
            <b v-else-if="selections[questionIndex] === optionIndex" aria-label="当前答案错误">×</b>
          </label>
        </div>
        <p v-if="selections[questionIndex] !== null" class="quiz-feedback" aria-live="polite">
          <strong>{{ selections[questionIndex] === question.answer ? '回答正确。' : '再想一步。' }}</strong>
          {{ question.explanation }}
        </p>
      </fieldset>
    </div>

    <div class="quiz-footer">
      <p v-if="answeredCount < questions.length">完成 4 题后，用错题定位需要回看的章节。</p>
      <p v-else-if="score === questions.length"><b>全部答对：</b>你已经掌握本页主线，可以进入 RViz 复现实操。</p>
      <p v-else><b>建议复习：</b>重点回看错误题对应的地图类型、构图闸门或风险权重小节。</p>
      <button type="button" @click="resetQuiz">重新作答</button>
    </div>
  </section>
</template>

<style scoped>
.chapter-quiz { margin: 1.25rem 0 2rem; padding: 20px; border: 1px solid var(--vp-c-divider); border-radius: 16px; background: var(--vp-c-bg-soft); }
.quiz-heading { display: flex; justify-content: space-between; gap: 18px; align-items: flex-start; }
.quiz-heading h3, .quiz-heading p { margin: 0; }
.quiz-heading > strong { color: var(--vp-c-brand-1); white-space: nowrap; }
.eyebrow { margin-bottom: 6px !important; color: var(--vp-c-brand-1); font-size: .78rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
.quiz-list { display: grid; gap: 14px; margin-top: 18px; }
.quiz-question { min-width: 0; margin: 0; padding: 14px; border: 1px solid var(--vp-c-divider); border-radius: 12px; background: var(--vp-c-bg); }
.quiz-question legend { padding: 0 5px; color: var(--vp-c-text-1); font-weight: 700; }
.quiz-options { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin-top: 9px; }
.quiz-option { display: grid; grid-template-columns: auto 26px 1fr auto; gap: 8px; align-items: center; min-height: 44px; padding: 8px 10px; border: 1px solid var(--vp-c-divider); border-radius: 9px; color: var(--vp-c-text-2); cursor: pointer; }
.quiz-option:hover, .quiz-option:focus-within { border-color: var(--vp-c-brand-1); }
.quiz-option.selected { background: var(--vp-c-brand-soft); }
.quiz-option.correct { border-color: var(--course-success); }
.quiz-option.wrong { border-color: var(--course-error); }
.quiz-option input { width: 16px; height: 16px; accent-color: var(--vp-c-brand-1); }
.quiz-option b { color: var(--course-success); font-size: 1.05rem; }
.quiz-option.wrong b { color: var(--course-error); }
.quiz-letter { display: grid; place-items: center; width: 24px; height: 24px; border-radius: 50%; background: var(--vp-c-bg-soft); color: var(--vp-c-text-1); font-size: .78rem; font-weight: 700; }
.quiz-feedback { margin: 10px 0 0; padding: 10px 12px; border-left: 4px solid var(--vp-c-brand-1); background: var(--vp-c-bg-soft); color: var(--vp-c-text-2); }
.quiz-feedback strong { color: var(--vp-c-text-1); }
.quiz-footer { display: flex; justify-content: space-between; gap: 14px; align-items: center; margin-top: 16px; }
.quiz-footer p { margin: 0; color: var(--vp-c-text-2); }
.quiz-footer button { min-height: 40px; padding: 8px 13px; border: 1px solid var(--vp-c-brand-1); border-radius: 9px; background: var(--vp-c-brand-soft); color: var(--vp-c-brand-1); font-weight: 700; cursor: pointer; white-space: nowrap; }
.quiz-footer button:hover, .quiz-footer button:focus-visible { background: var(--vp-c-brand-1); color: white; }
@media (max-width: 720px) {
  .chapter-quiz { padding: 14px; }
  .quiz-heading { display: block; }
  .quiz-heading > strong { display: block; margin-top: 8px; }
  .quiz-options { grid-template-columns: 1fr; }
  .quiz-footer { display: grid; }
  .quiz-footer button { width: 100%; }
}
</style>
