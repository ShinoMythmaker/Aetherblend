import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import type MarkdownIt from 'markdown-it'

export type Facts = Record<string, string>

type RepoEntry = {
  id: string
  version: string
  website: string
  archive_url: string
  blender_version_min: string
  blender_version_max?: string
}

export const REPO_URL = 'https://github.com/ShinoMythmaker/Aetherblend'
const MASTER_REPO_JSON =
  'https://raw.githubusercontent.com/ShinoMythmaker/FFXIV-Blender-Plugins/refs/heads/main/repo.json'
const MANIFEST_PATH = fileURLToPath(new URL('../../blender_manifest.toml', import.meta.url))

// Plugin id in the shared repo.json -> prefix of its facts ('' for AetherBlend itself)
const PLUGINS: Record<string, string> = { AetherBlend: '', meddle_tools: 'meddle_', FFGear: 'ffgear_' }

// ------------------------------
// Blender manifest
// ------------------------------

function readManifest(): Record<string, string> {
  const text = readFileSync(MANIFEST_PATH, 'utf-8')
  return Object.fromEntries([...text.matchAll(/^(\w+)\s*=\s*"([^"]*)"/gm)].map((m) => [m[1], m[2]]))
}

// ------------------------------
// Release metadata from the shared repo.json
// ------------------------------

function versionKey(version: string): number[] {
  return (version.match(/\d+/g) ?? []).map(Number)
}

function compareVersions(a: string, b: string): number {
  const [left, right] = [versionKey(a), versionKey(b)]
  for (let i = 0; i < Math.max(left.length, right.length); i++) {
    const diff = (left[i] ?? 0) - (right[i] ?? 0)
    if (diff !== 0) return diff
  }
  return 0
}

/** Link Blender accepts by drag and drop: the zip plus the repository it belongs to. */
function dragLink(archiveUrl: string, blenderMin: string): string {
  return `${archiveUrl}?repository=${encodeURIComponent(MASTER_REPO_JSON)}&blender_version_min=${blenderMin}`
}

function isCompatible(entry: RepoEntry, blenderMin: string): boolean {
  if (compareVersions(entry.blender_version_min, blenderMin) > 0) return false
  return !entry.blender_version_max || compareVersions(blenderMin, entry.blender_version_max) < 0
}

async function releaseFacts(blenderMin: string): Promise<Facts> {
  const response = await fetch(MASTER_REPO_JSON, { signal: AbortSignal.timeout(15_000) })
  if (!response.ok) throw new Error(`repo.json returned HTTP ${response.status}`)
  const { data: entries } = (await response.json()) as { data: RepoEntry[] }

  const facts: Facts = {}
  for (const [pluginId, prefix] of Object.entries(PLUGINS)) {
    const usable = entries.filter((entry) => entry.id === pluginId && isCompatible(entry, blenderMin))
    if (usable.length === 0) throw new Error(`No compatible release found for ${pluginId}.`)
    const best = usable.reduce((a, b) => (compareVersions(b.version, a.version) > 0 ? b : a))

    facts[prefix ? `${prefix}latest_zip` : 'latest_release_zip'] = best.archive_url
    facts[prefix ? `${prefix}latest_repo` : 'latest_release_repo'] = dragLink(best.archive_url, best.blender_version_min)
    if (prefix) {
      facts[`${prefix}version`] = best.version
      facts[`${prefix}github`] = best.website.replace(/\/+$/, '')
    }
  }
  return facts
}

/**
 * Values available as {{name}} in Markdown. A failed release lookup stops `build`,
 * but `dev` keeps working offline with placeholder links.
 */
export async function loadFacts(strict: boolean): Promise<Facts> {
  const manifest = readManifest()
  const blenderMin = manifest.blender_version_min
  const facts: Facts = {
    ab_version: manifest.version,
    blender_min: blenderMin.split('.').slice(0, 2).join('.'),
    ab_github: REPO_URL,
  }
  try {
    return { ...facts, ...(await releaseFacts(blenderMin)) }
  } catch (error) {
    const message = `Could not load release metadata: ${(error as Error).message}`
    if (strict) throw new Error(message)
    console.warn(`[facts] ${message} Using placeholder links.`)
    const placeholders = ['latest_release_zip', 'latest_release_repo', 'meddle_latest_zip', 'meddle_latest_repo', 'ffgear_latest_zip', 'ffgear_latest_repo']
    return { ...facts, ...Object.fromEntries(placeholders.map((key) => [key, '#'])), meddle_github: '#', ffgear_github: '#', meddle_version: '?', ffgear_version: '?' }
  }
}

// ------------------------------
// {{name}} replacement
// ------------------------------

const PLACEHOLDER = /\{\{\s*(\w+)\s*\}\}/g

/**
 * Replace {{name}} for known facts only. `\{\{` shows the braces literally; it becomes a Vue
 * expression because Vue would otherwise evaluate the braces, even inside inline code.
 */
export function applyFacts(text: string, facts: Facts): string {
  return text.replace(PLACEHOLDER, (match, key: string) => facts[key] ?? match).replaceAll('\\{\\{', "{{ '{{' }}")
}

/** markdown-it plugin: fills facts into the page text before it is parsed. */
export function factsPlugin(facts: Facts): (md: MarkdownIt) => void {
  return (md) => {
    md.core.ruler.before('normalize', 'aetherblend_facts', (state) => {
      state.src = applyFacts(state.src, facts)
      return true
    })
  }
}

/** Frontmatter is parsed before markdown-it runs, so it gets the same replacement here. */
export function applyFactsToData<T>(value: T, facts: Facts): T {
  if (typeof value === 'string') return applyFacts(value, facts) as T
  if (Array.isArray(value)) return value.map((item) => applyFactsToData(item, facts)) as T
  if (value && typeof value === 'object') {
    return Object.fromEntries(Object.entries(value).map(([key, item]) => [key, applyFactsToData(item, facts)])) as T
  }
  return value
}
