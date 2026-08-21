import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import './custom.css'
import TRGOverview from './components/TRGOverview.vue'
import RiskExplorer from './components/RiskExplorer.vue'
import SafetyFactorLab from './components/SafetyFactorLab.vue'
import EdgeCheckExplainer from './components/EdgeCheckExplainer.vue'
import ChapterQuiz from './components/ChapterQuiz.vue'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('TRGOverview', TRGOverview)
    app.component('RiskExplorer', RiskExplorer)
    app.component('SafetyFactorLab', SafetyFactorLab)
    app.component('EdgeCheckExplainer', EdgeCheckExplainer)
    app.component('ChapterQuiz', ChapterQuiz)
  }
} satisfies Theme
