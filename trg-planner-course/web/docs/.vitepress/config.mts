import { defineConfig } from 'vitepress'

export default defineConfig({
  title: 'TRG-Planner 视觉化课程',
  description: '用图解、公式和交互实验理解 Traversal Risk Graph 路径规划',
  lang: 'zh-CN',
  head: [['link', { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' }]],
  cleanUrls: true,
  lastUpdated: true,
  themeConfig: {
    nav: [
      { text: '算法主线', link: '/' },
      { text: 'RViz 复现', link: '/#如何在-ros-rviz-里看到它' },
      { text: '论文与源码', link: '/#论文信息与局限' }
    ],
    sidebar: [
      {
        text: 'TRG-Planner 课程',
        items: [
          { text: '1. 从通行性地图到 TRG', link: '/' },
          { text: '2. 风险、主方向与波前建图', link: '/#风险从哪里来' },
          { text: '3. 风险感知 A* 与 Γ', link: '/#路径代价为什么这样写' },
          { text: '4. ROS / RViz 复现', link: '/#如何在-ros-rviz-里看到它' },
          { text: '5. 论文信息与局限', link: '/#论文信息与局限' }
        ]
      }
    ],
    outline: { level: [2, 3], label: '本页目录' },
    socialLinks: [
      { icon: 'github', link: 'https://github.com/url-kaist/TRG-planner' }
    ],
    search: { provider: 'local' },
    footer: {
      message: '教学复现页 · 以论文和官方开源实现为准',
      copyright: 'TRG-Planner visual course'
    }
  }
})
