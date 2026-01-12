import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: true, // Listen on all local IPs
    port: 5173,
    watch: {
      usePolling: true, // Helps Docker detect file changes
    },
    hmr: {
      clientPort: 5173, // Forces the browser to use the correct port for updates
    },
  },
})