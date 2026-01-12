/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        healthBlue: '#0f172a', // Clean navy for a medical feel
      }
    },
  },
  plugins: [],
}