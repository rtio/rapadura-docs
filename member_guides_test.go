package guides

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func mdRead(t *testing.T, rel string) string {
	t.Helper()
	b, err := os.ReadFile(filepath.Join("docs", filepath.FromSlash(rel)))
	if err != nil {
		t.Fatal(err)
	}
	return string(b)
}

func dsWant(t *testing.T, page, label string, wants ...string) {
	t.Helper()
	for _, w := range wants {
		if !strings.Contains(page, w) {
			t.Errorf("%s: missing %q", label, w)
		}
	}
}

func dsRefuse(t *testing.T, page, label string, refused ...string) {
	t.Helper()
	for _, r := range refused {
		if strings.Contains(page, r) {
			t.Errorf("%s: should not contain %q", label, r)
		}
	}
}

// Every command and flag the profile guides show is the CLI's
// (internal/cli/profile.go and listing.go), in both languages, with the
// addresses a member is sent to.
func TestMemberProfileGuidesNameTheRealCommands(t *testing.T) {
	for _, rel := range []string{"en/profiles.md", "pt/perfil.md"} {
		page := mdRead(t, rel)
		dsWant(t, page, rel,
			"https://<handle>.rapadura.net", "https://rapadura.net/explore", "https://agents.rapadura.net/me/profile",
			"rapadura profile show", "rapadura profile claim maria-dev --revision 0 --display-name", "--listing-mode selected",
			"--all-projects-confirmed", "rapadura profile site set meetup-sobral.rapadura.space --revision 3",
			"--listed=true --title", "--listed=false", "rapadura profile set --revision 5 --handle maria-dev --enabled=true",
			"--enabled=false", "rapadura listing show meetup-sobral.rapadura.space",
			"rapadura listing set meetup-sobral.rapadura.space --revision 0", "--discoverable=true", "--discoverable=false",
			"profile_revision_conflict", "profile_handle_immutable", "profile_disabled", "```prompt")
		dsRefuse(t, page, rel, "rapadura profile enable", "rapadura explore", "--public", "rapadura listing add")
	}
}

// The landing and both overviews lead a member to rapadura.space, the
// profile guide, Explore and the recipe gallery, and say apps and the
// community Laravel site are for organizers. The gallery exists only in a
// build with the catalog, so the landing links to it by its gateway path.
func TestMemberLandingLeadsWithTheMemberPath(t *testing.T) {
	landing := mdRead(t, "index.md")
	dsWant(t, landing, "index.md",
		"nome.rapadura.space", "name.rapadura.space", `href="pt/perfil.html"`, `href="en/profiles.html"`,
		`href="/docs/pt/receitas.html"`, `href="/docs/en/recipes.html"`, "https://rapadura.net/explore",
		"organizadores", "organizers")
	dsRefuse(t, landing, "index.md", "nome.rapadura.net", "name.rapadura.net")
	for rel, wants := range map[string][]string{
		"en/index.md":           {"rapadura.space", "profiles.md", "/docs/en/recipes.html", "https://rapadura.net/explore", "organizers"},
		"pt/index.md":           {"rapadura.space", "perfil.md", "/docs/pt/receitas.html", "https://rapadura.net/explore", "organizadores"},
		"en/getting-started.md": {"meetup-sobral.rapadura.space", "meetup-sobral--v1.rapadura.space", "profiles.md", "Copy private link", "Reset private link", "Make public", "Make private"},
		"pt/comecando.md":       {"meetup-sobral.rapadura.space", "meetup-sobral--v1.rapadura.space", "perfil.md", "Copiar link privado", "Redefinir link privado", "Tornar pública", "Tornar privada"},
		"staff/en/apps.md":      {"organizers"},
		"staff/pt/apps.md":      {"organizadores"},
		"staff/en/laravel.md":   {"organizers"},
		"staff/pt/laravel.md":   {"organizadores"},
		"setup.md":              {"<name>.rapadura.space", "organizers"},
		"skill.md":              {"<slug>.rapadura.space", "rapadura profile", "rapadura listing"},
		"llms.txt":              {"rapadura.space", "rapadura profile", "rapadura listing", "https://rapadura.net/explore"},
		"agents.md":             {"rapadura.space", "en/profiles.md"},
	} {
		dsWant(t, mdRead(t, rel), rel, wants...)
	}
	for _, rel := range []string{"en/getting-started.md", "pt/comecando.md"} {
		dsRefuse(t, mdRead(t, rel), rel, "meetup-sobral.rapadura.net", "--zone phpcomrapadura.org")
	}
}

func TestWorkspaceGuidesNameTheControls(t *testing.T) {
	check := func(rel string, labels ...string) {
		t.Helper()
		// A label can wrap across lines in the Markdown source.
		page := strings.Join(strings.Fields(mdRead(t, rel)), " ")
		dsWant(t, page, rel, labels...)
	}
	for _, rel := range []string{"en/getting-started.md", "pt/comecando.md", "staff/en/index.md", "staff/pt/index.md"} {
		check(rel, "**Overview**", "`rapadura limits`", "**Laravel apps**")
	}
	for _, rel := range []string{"en/getting-started.md", "pt/comecando.md", "staff/en/apps.md", "staff/pt/apps.md"} {
		check(rel, "**Not yet published**", "**Open live site**")
	}
	for _, rel := range []string{"en/troubleshooting.md", "pt/problemas.md", "staff/en/apps.md", "staff/pt/apps.md", "staff/en/operations.md"} {
		check(rel, "**Reload this page**", "**Full hostname**", "**Operation state**", "**Filter operations**", "**Clear filters**")
	}
}

func TestCLIPassiveTelemetryDocumented(t *testing.T) {
	dsWant(t, mdRead(t, "en/rules.md"), "en/rules.md",
		"rapadura-cli/", "rapadura-mcp/", "rapadura-cli-update/",
		"Rapadura-Client-Context", "fmt=human|json", "env=tty|pipe|ci",
		"claude-desktop|claude-code|cursor|other", "Offline commands make zero network requests",
	)
	dsWant(t, mdRead(t, "pt/regras.md"), "pt/regras.md",
		"rapadura-cli/", "rapadura-mcp/", "rapadura-cli-update/",
		"Rapadura-Client-Context", "fmt=human|json", "env=tty|pipe|ci",
		"claude-desktop|claude-code|cursor|other", "Comandos offline não fazem nenhuma requisição de rede",
	)
	dsWant(t, mdRead(t, "en/getting-started.md"), "en/getting-started.md",
		"rules.md#cli-request-headers-and-privacy", "Rapadura-Client-Context",
	)
	dsWant(t, mdRead(t, "pt/comecando.md"), "pt/comecando.md",
		"regras.md#cabecalhos-da-cli-e-privacidade", "Rapadura-Client-Context",
	)
}

func TestCLIOptInTelemetryDocumented(t *testing.T) {
	dsWant(t, mdRead(t, "en/rules.md"), "en/rules.md",
		"Opt-in CLI telemetry", "rapadura telemetry on", "rapadura telemetry off",
		"rapadura telemetry status", "rapadura telemetry show",
		"DO_NOT_TRACK=1", "RAPADURA_TELEMETRY=0", "POST /v1/telemetry/cli",
		"duration_bucket", "update_package_managed", "archive_forbidden",
		"mcp_startup_failed", "Offline commands make zero network requests",
	)
	dsWant(t, mdRead(t, "pt/regras.md"), "pt/regras.md",
		"Telemetria opcional da CLI", "rapadura telemetry on", "rapadura telemetry off",
		"rapadura telemetry status", "rapadura telemetry show",
		"DO_NOT_TRACK=1", "RAPADURA_TELEMETRY=0", "POST /v1/telemetry/cli",
		"duration_bucket", "update_package_managed", "archive_forbidden",
		"mcp_startup_failed", "Comandos offline não fazem nenhuma requisição de rede",
	)
	dsWant(t, mdRead(t, "en/getting-started.md"), "en/getting-started.md",
		"rapadura telemetry show", "rapadura telemetry on|off|status", "DO_NOT_TRACK=1", "RAPADURA_TELEMETRY=0",
	)
	dsWant(t, mdRead(t, "pt/comecando.md"), "pt/comecando.md",
		"rapadura telemetry show", "rapadura telemetry on|off|status", "DO_NOT_TRACK=1", "RAPADURA_TELEMETRY=0",
	)
}

func TestCustomDomainDocsCoverOwnerApprovalAndDNSOnly(t *testing.T) {
	dsWant(t, mdRead(t, "en/recipes-static.md"), "en/recipes-static.md",
		"A record, DNS-only, not proxied through a CDN at least until the certificate exists",
		"Set the A record to DNS-only (not proxied through a CDN) at least until the\ncertificate is issued",
		"When the sole owner files a request from the CLI, R-AUTH-4\nrefuses the filing token so the browser `/approvals` page is the intended\nsingle-machine approval route (or another machine's login).",
	)
	dsWant(t, mdRead(t, "pt/receitas-estaticos.md"), "pt/receitas-estaticos.md",
		"A record, DNS-only, not proxied through a CDN at least until the certificate exists",
		"Configure o registro A como somente DNS (sem proxy de CDN) pelo menos até o\ncertificado ser emitido",
		"Quando o único owner abre um pedido pela CLI, a regra\nR-AUTH-4 recusa o token que abriu o pedido, então a página `/approvals` no\nnavegador é o caminho previsto de aprovação numa única máquina (ou o login em\noutra máquina).",
	)
}

func TestUnknownCommandTroubleshootingDocumented(t *testing.T) {
	for _, rel := range []string{"en/troubleshooting.md", "pt/problemas.md"} {
		dsWant(t, mdRead(t, rel), rel,
			`## "unknown command"`,
			`unknown command "update"`,
			`unknown command "agent"`,
			"v0.19.0",
			"curl -fsSL https://agents.rapadura.net/install.sh | sh",
		)
	}
}

func TestStaticSiteCIRecipeAndPWACachingDocumented(t *testing.T) {
	shared := []string{
		"application/manifest+json",
		"sw.js",
		"service-worker.js",
		"Cache-Control: no-cache",
		"workflow_dispatch:",
		"concurrency:",
		"group: rapadura-publish",
		"cancel-in-progress: false",
		"permissions:",
		"contents: read",
		"timeout-minutes: 15",
		"corepack enable",
		"cache: pnpm",
		"pnpm install --frozen-lockfile",
		"--ttl 90d",
	}
	en := mdRead(t, "en/recipes-static.md")
	dsWant(t, en, "en/recipes-static.md", append(shared,
		"Agent tokens expire in at most 90 days",
		"update the `RAPADURA_TOKEN` secret",
	)...)
	pt := mdRead(t, "pt/receitas-estaticos.md")
	dsWant(t, pt, "pt/receitas-estaticos.md", append(shared,
		"Tokens de agente expiram em no máximo 90 dias",
		"atualize o secret `RAPADURA_TOKEN`",
	)...)
}
