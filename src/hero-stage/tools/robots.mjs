// Exports the players' robots used on the site from the app's own drawing code
// (src/09k-robot-face.js and leadish/js/robots.js in the app's repo), so they are
// the same robots people see in Leadish. Run from the site's root:
//   node src/hero-stage/tools/robots.mjs /path/to/the/app
import { createRequire } from 'node:module'
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join, resolve } from 'node:path'
import vm from 'node:vm'

const app = process.argv[2]
if (!app) throw new Error('Usage: node src/hero-stage/tools/robots.mjs /path/to/the/app')

// Each sample player: the account the robot is drawn from, and which look they picked
const PLAYERS = { noor: 9, sara: 11, omar: 6, maha: 6, yousef: 7 }

const page = vm.createContext({})
vm.runInContext('var window = this, self = this', page)
vm.runInContext(readFileSync(join(app, 'leadish/js/robots.js'), 'utf8'), page)

const face = createRequire(import.meta.url)(resolve(app, 'src/09k-robot-face.js'))
face.use(page.DiceRobots)

mkdirSync('assets/robots', { recursive: true })
for (const [name, look] of Object.entries(PLAYERS)) {
  const uri = face.uri(name, look)
  writeFileSync(`assets/robots/${name}.svg`, decodeURIComponent(uri.slice(uri.indexOf(',') + 1)))
}
