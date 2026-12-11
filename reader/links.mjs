export const main = 'trureturing'
export const theories = 'trureturing-source-theories'
const organization = 'the-omega-institute'
const local = 'https://repository.invalid'
const manuscriptPrograms = 'https://github.com/the-omega-institute/trureturing-experiments/blob/8f34ab6e21dd646bbc2cebb801c094ae96a6fdf4/experiments/'
const combinatoricsPrograms = 'https://github.com/the-omega-institute/trureturing-experiments/blob/e018a7fc8ff2c74d26b37b616991fe7a4c2e7257/experiments/'

const authorGuides = new Map([
  ['docs/develop/theory/ERDOS_272_AP_INTERSECTION_ENDGAME.md', 'erdos272'],
  ['docs/develop/theory/ERDOS_699_BINOMIAL_COMMON_PRIME.md', 'erdos699-lucas'],
  ['docs/develop/theory/KNESER_TRIANGLE_RAMSEY.md', 'kneser-embeddings']
])

export function authorGuide(path) {
  const project = authorGuides.get(path)
  return project && combinatoricsPrograms + project + '/author/README.md'
}

const cfmpDirectory = 'tools/scripts/agent/cfmp/'
const toolsPrograms = new Map([
  ['rt/verify_fig8_f9_exact_rt.py', 'figure-eight-f9'],
  ['rt/verify_bouquet3_f13.py', 'figure-eight-f9'],
  ['rt/verify_bouquet_k_msrd.py', 'figure-eight-f9'],
  ['grid-parity-transport/verify_parity_transport.py', 'grid-parity-transport']
])

export const isManuscript = path => /^docs\/develop\/(?:archive\/)?theory\/.+\.md$/i.test(path)
export const isLibraryNote = path => /^Library\/.+\.md$/i.test(path)
export const validPath = path => typeof path === 'string' && !/[\\\u0000-\u001f]/.test(path) &&
  path.split('/').every(part => part && part !== '.' && part !== '..')
const encodePath = path => path.split('/').map(encodeURIComponent).join('/')

export function owner(path, sourceFiles, from = main) {
  if (isManuscript(path) || path.startsWith('Meta/Digestion/')) return theories
  if (path.startsWith('Library/')) return main
  if (from === theories && sourceFiles.has(path)) return theories
  return main
}

export function sourceUrl(repo, path, raw = false, directory = false) {
  const root = raw ? 'https://raw.githubusercontent.com' : 'https://github.com'
  const view = raw ? 'dev' : directory ? 'tree/dev' : 'blob/dev'
  return `${root}/${organization}/${repo}/${view}/${encodePath(path)}`
}

export function readerUrl(site, path, repo = owner(path, new Set())) {
  const url = new URL(site)
  url.search = ''
  url.hash = ''
  url.searchParams.set('path', path)
  if (repo !== owner(path, new Set())) url.searchParams.set('repo', repo)
  return url.href
}

// Resolve with repository-root semantics before choosing a destination repository.
export function resolveLink(href, current, site, sourceFiles, image = false) {
  if (href.startsWith('#') || !href) return href
  const url = new URL(href, local + '/' + encodePath(current.path))
  if (!image && url.origin === 'https://github.com') {
    const prefix = '/the-omega-institute/trureturing-tools/blob/1e14271f6bbf7b7ed8136a36039f760a42dd73b8/tools/scripts/agent/'
    const file = url.pathname.startsWith(prefix) && url.pathname.slice(prefix.length)
    const project = toolsPrograms.get(file)
    if (project) return manuscriptPrograms + project + '/author/' + file.split('/').at(-1) + url.search + url.hash
  }
  if (url.origin !== local) return href
  const path = decodeURIComponent(url.pathname.slice(1)).replace(/\/$/, '')
  if (!validPath(path)) return href
  if (!image && /^tools\/scripts\/agent\/cfmp\/cfmp_[a-z_]+_check\.py$/.test(path)) {
    return manuscriptPrograms + 'cfmp-fibonacci/author/' + encodePath(path.slice(cfmpDirectory.length)) + url.search + url.hash
  }
  const repo = owner(path, sourceFiles, current.repo)
  if (!image && /\.md$/i.test(path)) return readerUrl(site, path, repo) + url.hash
  return sourceUrl(repo, path, image, url.pathname.endsWith('/')) + url.search + url.hash
}
