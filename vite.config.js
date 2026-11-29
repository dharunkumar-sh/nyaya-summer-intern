import fs from 'node:fs'
import path from 'node:path'
import process from 'node:process'
import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

function seoBuildPlugin() {
  return {
    name: 'tolnyaya-seo-build',
    closeBundle() {
      const distDir = path.resolve(process.cwd(), 'dist')
      const siteUrl = (process.env.VITE_SITE_URL || 'https://tolnyaya.org').replace(/\/+$/, '')
      const today = new Date().toISOString().slice(0, 10)
      const sitemapPath = path.join(distDir, 'sitemap.xml')
      if (fs.existsSync(sitemapPath)) {
        const updated = fs
          .readFileSync(sitemapPath, 'utf8')
          .replace(/https:\/\/tolnyaya\.org/g, siteUrl)
          .replace(/<lastmod>[^<]+<\/lastmod>/g, `<lastmod>${today}</lastmod>`)
        fs.writeFileSync(sitemapPath, updated, 'utf8')
      }
      const robotsPath = path.join(distDir, 'robots.txt')
      if (fs.existsSync(robotsPath)) {
        const updated = fs
          .readFileSync(robotsPath, 'utf8')
          .replace(/https:\/\/tolnyaya\.org/g, siteUrl)
        fs.writeFileSync(robotsPath, updated, 'utf8')
      }
    },
  }
}

// https://vite.dev/config/
export default defineConfig({
  plugins: [
    react(),
    tailwindcss(),
    seoBuildPlugin(),
  ],
  optimizeDeps: {
    include: ['d3'],
  },
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (!id.includes('node_modules')) return undefined
          if (
            id.includes('react-router') ||
            id.includes('react-dom') ||
            id.includes('/react/') ||
            id.includes('\\react\\')
          ) {
            return 'react-vendor'
          }
          if (id.includes('d3')) return 'd3-vendor'
          if (id.includes('recharts')) return 'charts-vendor'
          if (id.includes('lucide-react')) return 'icons-vendor'
          return undefined
        },
      },
    },
  },
  server: {
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:5000',
        changeOrigin: true,
      },
    },
  },
})

