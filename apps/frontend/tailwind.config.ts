import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './app/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        background: '#080a0f',
        foreground: '#f0f4ff',
        card: 'rgba(13,16,23,0.85)',
        'card-lighter': 'rgba(13,16,23,0.6)',
        'cyan': '#00d4ff',
        'violet': '#7c3aed',
        'magenta': '#e040fb',
        'electric': '#6378ff',
        'green': '#10f08a',
        'red': '#ff4757',
        'amber': '#ffb347',
        'orange': '#ff8c42',
      },
      fontFamily: {
        'grotesk': ['Space Grotesk', 'system-ui', 'sans-serif'],
        'mono': ['JetBrains Mono', 'monospace'],
      },
      animation: {
        'float': 'float 8s ease-in-out infinite',
        'pulse-slow': 'pulse 2s ease-in-out infinite',
      },
    },
  },
  plugins: [],
}

export default config
