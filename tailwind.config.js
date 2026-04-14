/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./app/templates/*.html",
    "./app/static/js/*.js"
  ],
  theme: {
    extend: {
      colors: {
        'bg-color': '#F5F5F5',
        'text-primary': '#1A1A1A',
        'text-secondary': '#666666',
        'accent-color': '#0066FF',
        'border-color': '#1A1A1A',
        'hover-bg': '#1A1A1A',
        'hover-text': '#FFFFFF'
      },
      fontFamily: {
        'inter': ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
        'jetbrains': ['JetBrains Mono', 'Menlo', 'monospace']
      },
      borderWidth: {
        '3': '3px',
        '2': '2px'
      },
      boxShadow: {
        'beast': '4px 4px 0px 0px #1A1A1A'
      }
    },
  },
  plugins: [],
}