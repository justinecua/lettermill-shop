import { mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { Resvg } from '@resvg/resvg-js'
import { renderSite } from '../dist-server/entry-server.js'

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..')
const DIST = join(ROOT, 'dist')
const SERVER_BUILD = join(ROOT, 'dist-server')
const PREVIEWS = join(DIST, 'previews')
const BRAND_FILES = ['logo.json', 'mark.json']
const PLACEHOLDERS = ['<title>Lettermill</title>', '<div id="root"></div>']

function prerender() {
  const readJson = (file) => JSON.parse(readFileSync(file, 'utf8'))
  const template = readFileSync(join(DIST, 'index.html'), 'utf8')
  const missing = PLACEHOLDERS.filter((placeholder) => !template.includes(placeholder))
  if (missing.length) throw new Error(`index.html is missing ${missing.join(' and ')}`)

  const css = readFileSync(join(ROOT, 'src', 'index.css'), 'utf8')
  const colors = Object.fromEntries(
    [...css.matchAll(/--color-([a-z-]+):\s*(#[0-9a-f]{3,8});/gi)].map(([, name, value]) => [name, value]),
  )
  const previews = Object.fromEntries(
    readdirSync(PREVIEWS)
      .filter((name) => name.endsWith('.json') && !BRAND_FILES.includes(name))
      .map((name) => [name.replace(/\.json$/, ''), readJson(join(PREVIEWS, name))]),
  )
  const files = renderSite({
    template,
    previews,
    logo: readJson(join(PREVIEWS, 'logo.json')),
    mark: readJson(join(PREVIEWS, 'mark.json')),
    colors,
  })
  if (new Set(files.map((file) => file.file)).size !== files.length) {
    throw new Error('Two pages share the same path. Check font slugs against category keys.')
  }

  files.forEach((file) => {
    const target = join(DIST, file.file)
    mkdirSync(dirname(target), { recursive: true })
    writeFileSync(target, file.svg ? new Resvg(file.svg).render().asPng() : file.text)
  })
  rmSync(SERVER_BUILD, { recursive: true, force: true })
  console.log(`Prerendered ${files.length} files.`)
}

prerender()
