import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import './content.css'
import './home.css'

// Pick one look by changing this import:
//   ./themes/default.css      plain VitePress
//   ./themes/lightweight.css  VitePress with the AetherBlend accent color
//   ./themes/aetherblend.css  the earlier custom look (saved as it was)
import './themes/aetherblend.css'

export default { extends: DefaultTheme } satisfies Theme
