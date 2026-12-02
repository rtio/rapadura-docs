// Package guides exposes the staff Laravel guides for the service's policy tests.
package guides

import "embed"

// Laravel contains both published Markdown sources, in their repository paths.
//
//go:embed docs/staff/en/laravel.md docs/staff/pt/laravel.md
var Laravel embed.FS

// AgentIndex is the published machine-readable member index.
//
//go:embed docs/llms.txt
var AgentIndex string
