/** @type {import('tailwindcss').Config} */
export default {

  content: [

    "./index.html",

    "./src/**/*.{js,ts,jsx,tsx}",
  ],

  theme: {

    extend: {

      colors: {

        primary: "#7C3AED",

        secondary: "#06B6D4",

        background: "#050816",

        surface: "rgba(255,255,255,0.08)",
      },

      backdropBlur: {

        xs: "2px",
      },

      boxShadow: {

        glow: "0 0 20px rgba(124,58,237,0.35)",
      },
    },
  },

  plugins: [],
}