import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        lunar: {
          dark: '#0a0e1a',
          darker: '#060810',
          light: '#1a1f2e',
        },
        ice: {
          DEFAULT: '#1D9E75',
          light: '#E1F5EE',
          dark: '#085041',
        },
        crater: {
          DEFAULT: '#BA7517',
          light: '#FAEEDA',
          dark: '#854F0B',
        },
        hazard: {
          DEFAULT: '#A32D2D',
          light: '#FCEBEB',
          dark: '#8B2222',
        },
        safe: {
          DEFAULT: '#3B6D11',
          light: '#EAF3DE',
          dark: '#2A5210',
        },
        info: {
          DEFAULT: '#185FA5',
          light: '#E6F1FB',
          dark: '#124A85',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
      },
    },
  },
  plugins: [],
}
export default config
