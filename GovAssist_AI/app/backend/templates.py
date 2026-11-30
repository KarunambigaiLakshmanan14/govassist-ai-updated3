from chatbot_ui import CHATBOT_STYLES, CHATBOT_HTML, CHATBOT_SCRIPTS

SAAS_STYLES = '''
:root {
    --bg-canvas: #f8fafc;
    --bg-surface: #ffffff;
    --bg-subtle: #f1f5f9;
    --sidebar-bg: #0b1120;
    --sidebar-surface: #111827;
    --sidebar-border: rgba(148, 163, 184, 0.14);
    --text-primary: #0f172a;
    --text-secondary: #475569;
    --text-muted: #64748b;
    --border-color: #e2e8f0;
    --border-strong: #cbd5e1;
    --brand-primary: #2563eb;
    --brand-primary-hover: #1d4ed8;
    --brand-primary-soft: #eff6ff;
    --brand-saffron: #ea580c;
    --brand-saffron-soft: #fff7ed;
    --brand-emerald: #059669;
    --brand-emerald-soft: #ecfdf5;
    --brand-amber: #d97706;
    --brand-amber-soft: #fffbeb;
    --brand-rose: #dc2626;
    --brand-rose-soft: #fef2f2;
    --brand-indigo: #4f46e5;
    --brand-indigo-soft: #eef2ff;
    --shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
    --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.06), 0 4px 12px rgba(15, 23, 42, 0.03);
    --shadow-md: 0 10px 25px -5px rgba(15, 23, 42, 0.08), 0 4px 10px -6px rgba(15, 23, 42, 0.04);
    --radius-sm: 8px;
    --radius-md: 12px;
    --radius-lg: 16px;
    --radius-xl: 20px;
    --sidebar-w: 268px;
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: var(--bg-canvas);
    color: var(--text-primary);
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
}

.mono, code {
    font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

.num-tabular {
    font-variant-numeric: tabular-nums;
}

/* App Shell */
.app-shell {
    display: flex;
    min-height: 100vh;
}

.sidebar {
    width: var(--sidebar-w);
    background: var(--sidebar-bg);
    color: #f8fafc;
    border-right: 1px solid var(--sidebar-border);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: fixed;
    top: 0;
    left: 0;
    bottom: 0;
    z-index: 50;
    transition: transform 0.25s cubic-bezier(0.4, 0, 0.2, 1);
}

.sidebar-tricolor {
    height: 3px;
    background: linear-gradient(90deg, #ff6b00 0%, #ffffff 50%, #16a34a 100%);
    width: 100%;
    flex-shrink: 0;
}

.sidebar-scroll {
    padding: 20px 16px;
    overflow-y: auto;
    flex: 1;
}

.brand-lockup {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 4px 8px 18px;
    border-bottom: 1px solid var(--sidebar-border);
    margin-bottom: 18px;
    text-decoration: none;
    color: inherit;
}

.brand-mark {
    width: 36px;
    height: 36px;
    border-radius: 10px;
    background: linear-gradient(135deg, #2563eb 0%, #4f46e5 100%);
    display: grid;
    place-items: center;
    color: #ffffff;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
    flex-shrink: 0;
}

.brand-mark svg {
    width: 19px;
    height: 19px;
}

.brand-text-wrap {
    display: flex;
    flex-direction: column;
    min-width: 0;
}

.brand-name {
    font-size: 1.02rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #ffffff;
    line-height: 1.2;
}

.brand-sub {
    font-size: 0.68rem;
    font-weight: 600;
    color: #94a3b8;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    margin-top: 2px;
}

.nav-section-label {
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #64748b;
    padding: 0 10px;
    margin: 16px 0 8px;
}

.nav-list {
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.nav-item {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 12px;
    border-radius: 10px;
    color: #cbd5e1;
    text-decoration: none;
    font-size: 0.86rem;
    font-weight: 600;
    transition: all 0.16s ease;
    border: 1px solid transparent;
}

.nav-item svg {
    width: 17px;
    height: 17px;
    flex-shrink: 0;
    opacity: 0.8;
}

.nav-item:hover {
    background: rgba(255, 255, 255, 0.06);
    color: #ffffff;
}

.nav-item.active {
    background: rgba(37, 99, 235, 0.18);
    color: #ffffff;
    border-color: rgba(59, 130, 246, 0.35);
}

.nav-item.active svg {
    color: #60a5fa;
    opacity: 1;
}

.sidebar-footer {
    padding: 14px 16px 18px;
    border-top: 1px solid var(--sidebar-border);
    background: rgba(15, 23, 42, 0.6);
}

.user-card {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--sidebar-border);
    margin-bottom: 10px;
}

.user-avatar {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    background: linear-gradient(135deg, #ea580c, #f97316);
    color: #ffffff;
    font-weight: 800;
    font-size: 0.85rem;
    display: grid;
    place-items: center;
    flex-shrink: 0;
}

.user-meta {
    min-width: 0;
    flex: 1;
}

.user-name {
    font-size: 0.82rem;
    font-weight: 700;
    color: #f8fafc;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.user-role {
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #93c5fd;
}

.logout-link {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    width: 100%;
    padding: 9px 12px;
    border-radius: 10px;
    background: rgba(239, 68, 68, 0.12);
    border: 1px solid rgba(239, 68, 68, 0.25);
    color: #fca5a5;
    text-decoration: none;
    font-size: 0.82rem;
    font-weight: 700;
    transition: all 0.16s ease;
}

.logout-link svg {
    width: 15px;
    height: 15px;
}

.logout-link:hover {
    background: #dc2626;
    color: #ffffff;
    border-color: #dc2626;
}

/* Main Viewport */
.main-viewport {
    flex: 1;
    margin-left: var(--sidebar-w);
    min-width: 0;
    display: flex;
    flex-direction: column;
}

.topbar {
    position: sticky;
    top: 0;
    z-index: 30;
    min-height: 68px;
    background: rgba(255, 255, 255, 0.88);
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border-color);
    padding: 12px 28px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
}

.topbar-left {
    display: flex;
    align-items: center;
    gap: 14px;
    min-width: 0;
}

.mobile-menu-btn {
    display: none;
    align-items: center;
    justify-content: center;
    width: 38px;
    height: 38px;
    border-radius: 10px;
    border: 1px solid var(--border-color);
    background: #ffffff;
    color: var(--text-primary);
    cursor: pointer;
    flex-shrink: 0;
}

.mobile-menu-btn svg {
    width: 20px;
    height: 20px;
}

.page-heading-group {
    min-width: 0;
}

.page-title {
    font-size: 1.15rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: var(--text-primary);
    line-height: 1.25;
}

.page-subtitle {
    font-size: 0.78rem;
    color: var(--text-muted);
    font-weight: 500;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.topbar-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.content-container {
    width: 100%;
    max-width: 1280px;
    margin: 0 auto;
    padding: 28px;
    flex: 1;
}

.sidebar-backdrop {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.55);
    backdrop-filter: blur(2px);
    z-index: 40;
}

.sidebar-backdrop.open {
    display: block;
}

/* Surfaces & Cards */
.card {
    background: var(--bg-surface);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-sm);
    padding: 24px;
}

.card + .card,
.section-gap {
    margin-top: 24px;
}

.card-header {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
    margin-bottom: 18px;
}

.card-title {
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: -0.015em;
    color: var(--text-primary);
}

.card-desc {
    font-size: 0.84rem;
    color: var(--text-muted);
    margin-top: 3px;
}

/* Hero Banner */
.hero-banner {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 65%, #1e3a8a 100%);
    color: #ffffff;
    border-radius: var(--radius-xl);
    padding: 28px 32px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 24px;
    flex-wrap: wrap;
    box-shadow: var(--shadow-md);
    border: 1px solid rgba(255, 255, 255, 0.08);
    position: relative;
    overflow: hidden;
}

.hero-banner::after {
    content: '';
    position: absolute;
    right: -60px;
    top: -60px;
    width: 240px;
    height: 240px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(59, 130, 246, 0.25) 0%, transparent 70%);
    pointer-events: none;
}

.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 10px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.18);
    color: #bfdbfe;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.hero-banner h1 {
    font-size: 1.65rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    line-height: 1.2;
    margin-bottom: 8px;
}

.hero-banner p {
    color: #cbd5e1;
    font-size: 0.9rem;
    max-width: 620px;
}

.hero-cta-group {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    z-index: 1;
}

/* KPI Grid */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 16px;
}

.kpi-grid-3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px;
}

.kpi-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 18px 20px;
    box-shadow: var(--shadow-xs);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: transform 0.16s ease, box-shadow 0.16s ease;
}

.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-sm);
}

.kpi-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 10px;
}

.kpi-label {
    font-size: 0.76rem;
    font-weight: 700;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.04em;
}

.kpi-icon {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    display: grid;
    place-items: center;
    flex-shrink: 0;
}

.kpi-icon.blue { background: var(--brand-primary-soft); color: var(--brand-primary); }
.kpi-icon.emerald { background: var(--brand-emerald-soft); color: var(--brand-emerald); }
.kpi-icon.saffron { background: var(--brand-saffron-soft); color: var(--brand-saffron); }
.kpi-icon.indigo { background: var(--brand-indigo-soft); color: var(--brand-indigo); }
.kpi-icon.amber { background: var(--brand-amber-soft); color: var(--brand-amber); }
.kpi-icon.rose { background: var(--brand-rose-soft); color: var(--brand-rose); }

.kpi-value {
    font-size: 1.6rem;
    font-weight: 800;
    letter-spacing: -0.025em;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
    line-height: 1.15;
}

.kpi-meta {
    font-size: 0.76rem;
    color: var(--text-muted);
    margin-top: 6px;
    font-weight: 500;
}

.kpi-card.highlight-emerald {
    background: linear-gradient(135deg, #ecfdf5 0%, #ffffff 100%);
    border-color: #a7f3d0;
}

.kpi-card.highlight-emerald .kpi-value {
    color: #047857;
}

/* Grid helpers */
.grid-2 {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
}

.grid-3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 18px;
}

.grid-asymmetric {
    display: grid;
    grid-template-columns: 1fr 1.35fr;
    gap: 20px;
}

/* Charts */
.chart-box {
    display: flex;
    align-items: center;
    gap: 24px;
    flex-wrap: wrap;
}

.donut-wrap {
    position: relative;
    width: 156px;
    height: 156px;
    flex-shrink: 0;
}

.donut-center {
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    pointer-events: none;
}

.donut-center strong {
    font-size: 1.45rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1.1;
}

.donut-center span {
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--text-muted);
}

.chart-legend {
    flex: 1;
    min-width: 180px;
    display: grid;
    gap: 10px;
}

.legend-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 9px 12px;
    border-radius: 10px;
    background: var(--bg-canvas);
    border: 1px solid var(--border-color);
    font-size: 0.82rem;
}

.legend-left {
    display: flex;
    align-items: center;
    gap: 8px;
    font-weight: 600;
    color: var(--text-secondary);
}

.legend-dot {
    width: 10px;
    height: 10px;
    border-radius: 999px;
    flex-shrink: 0;
}

.legend-val {
    font-weight: 800;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
}

.bar-list {
    display: grid;
    gap: 12px;
}

.bar-item-head {
    display: flex;
    justify-content: space-between;
    font-size: 0.8rem;
    font-weight: 600;
    color: var(--text-secondary);
    margin-bottom: 5px;
}

.bar-track {
    height: 8px;
    background: var(--bg-subtle);
    border-radius: 999px;
    overflow: hidden;
}

.bar-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #2563eb, #4f46e5);
    transition: width 0.5s ease;
}

.bar-fill.emerald { background: linear-gradient(90deg, #059669, #10b981); }
.bar-fill.saffron { background: linear-gradient(90deg, #ea580c, #f97316); }
.bar-fill.amber { background: linear-gradient(90deg, #d97706, #f59e0b); }
.bar-fill.rose { background: linear-gradient(90deg, #dc2626, #ef4444); }
.bar-fill.indigo { background: linear-gradient(90deg, #4f46e5, #6366f1); }

/* Buttons */
.btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 7px;
    padding: 10px 16px;
    border-radius: 10px;
    font-size: 0.85rem;
    font-weight: 700;
    text-decoration: none;
    cursor: pointer;
    border: 1px solid transparent;
    transition: all 0.16s ease;
    line-height: 1.2;
    font-family: inherit;
    white-space: nowrap;
}

.btn svg {
    width: 16px;
    height: 16px;
    flex-shrink: 0;
}

.btn-primary {
    background: var(--brand-primary);
    color: #ffffff;
    box-shadow: 0 2px 6px rgba(37, 99, 235, 0.25);
}

.btn-primary:hover {
    background: var(--brand-primary-hover);
    transform: translateY(-1px);
}

.btn-saffron {
    background: linear-gradient(135deg, #ea580c, #f97316);
    color: #ffffff;
    box-shadow: 0 4px 12px rgba(234, 88, 12, 0.25);
}

.btn-saffron:hover {
    filter: brightness(1.04);
    transform: translateY(-1px);
}

.btn-emerald {
    background: var(--brand-emerald);
    color: #ffffff;
    box-shadow: 0 2px 6px rgba(5, 150, 105, 0.25);
}

.btn-emerald:hover {
    background: #047857;
    transform: translateY(-1px);
}

.btn-dark {
    background: #0f172a;
    color: #ffffff;
}

.btn-dark:hover {
    background: #1e293b;
}

.btn-outline {
    background: #ffffff;
    color: var(--text-primary);
    border-color: var(--border-strong);
}

.btn-outline:hover {
    background: var(--bg-canvas);
    border-color: #94a3b8;
}

.btn-ghost-danger {
    background: var(--brand-rose-soft);
    color: var(--brand-rose);
    border-color: #fecaca;
    padding: 7px 12px;
    font-size: 0.78rem;
}

.btn-ghost-danger:hover {
    background: var(--brand-rose);
    color: #ffffff;
    border-color: var(--brand-rose);
}

.btn-sm {
    padding: 7px 12px;
    font-size: 0.78rem;
    border-radius: 8px;
}

.btn-lg {
    padding: 13px 22px;
    font-size: 0.94rem;
    border-radius: 12px;
}

.btn-block {
    width: 100%;
}

/* Badges & Pills */
.badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 0.73rem;
    font-weight: 700;
    line-height: 1.2;
    white-space: nowrap;
}

.badge-blue { background: var(--brand-primary-soft); color: var(--brand-primary); border: 1px solid #bfdbfe; }
.badge-indigo { background: var(--brand-indigo-soft); color: var(--brand-indigo); border: 1px solid #c7d2fe; }
.badge-saffron { background: var(--brand-saffron-soft); color: #c2410c; border: 1px solid #fed7aa; }
.badge-emerald { background: var(--brand-emerald-soft); color: #047857; border: 1px solid #a7f3d0; }
.badge-amber { background: var(--brand-amber-soft); color: #b45309; border: 1px solid #fde68a; }
.badge-rose { background: var(--brand-rose-soft); color: #dc2626; border: 1px solid #fecaca; }
.badge-slate { background: var(--bg-subtle); color: var(--text-secondary); border: 1px solid var(--border-color); }

/* Status Badges */
.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 11px;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 700;
    white-space: nowrap;
}

.status-badge::before {
    content: '';
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: currentColor;
}

.status-Submitted { background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }
.status-Under-Review { background: #fffbeb; color: #b45309; border: 1px solid #fde68a; }
.status-Approved { background: #ecfdf5; color: #047857; border: 1px solid #a7f3d0; }
.status-Rejected { background: #fef2f2; color: #dc2626; border: 1px solid #fecaca; }

/* Forms */
.form-section-title {
    font-size: 0.85rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--brand-primary);
    margin: 22px 0 14px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border-color);
    display: flex;
    align-items: center;
    gap: 8px;
}

.form-group {
    margin-bottom: 14px;
}

.form-group label,
.field-label {
    display: block;
    font-size: 0.8rem;
    font-weight: 700;
    color: #334155;
    margin-bottom: 6px;
}

.form-control,
input[type="text"],
input[type="number"],
input[type="password"],
input[type="email"],
select,
textarea {
    width: 100%;
    padding: 10px 13px;
    border: 1px solid var(--border-strong);
    border-radius: 10px;
    font-size: 0.88rem;
    font-family: inherit;
    color: var(--text-primary);
    background: #ffffff;
    outline: none;
    transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

input:focus,
select:focus,
textarea:focus {
    border-color: var(--brand-primary);
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
}

/* Tables */
.table-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 16px;
}

.search-box {
    position: relative;
    flex: 1;
    min-width: 220px;
    max-width: 360px;
}

.search-box svg {
    position: absolute;
    left: 12px;
    top: 50%;
    transform: translateY(-50%);
    width: 16px;
    height: 16px;
    color: #94a3b8;
    pointer-events: none;
}

.search-box input {
    padding-left: 36px;
    background: var(--bg-canvas);
}

.filter-pills {
    display: flex;
    align-items: center;
    gap: 6px;
    flex-wrap: wrap;
}

.filter-pill {
    padding: 6px 12px;
    border-radius: 999px;
    border: 1px solid var(--border-color);
    background: #ffffff;
    color: var(--text-secondary);
    font-size: 0.78rem;
    font-weight: 700;
    cursor: pointer;
    font-family: inherit;
    transition: all 0.15s ease;
}

.filter-pill:hover {
    border-color: var(--brand-primary);
    color: var(--brand-primary);
}

.filter-pill.active {
    background: var(--brand-primary);
    border-color: var(--brand-primary);
    color: #ffffff;
}

.table-wrap {
    width: 100%;
    overflow-x: auto;
    border: 1px solid var(--border-color);
    border-radius: var(--radius-md);
    background: #ffffff;
}

.saas-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.85rem;
    min-width: 640px;
}

.saas-table thead th {
    background: #f8fafc;
    color: #475569;
    font-size: 0.74rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    padding: 12px 14px;
    text-align: left;
    border-bottom: 1px solid var(--border-color);
    white-space: nowrap;
}

.saas-table tbody td {
    padding: 13px 14px;
    border-bottom: 1px solid #f1f5f9;
    color: var(--text-primary);
    vertical-align: middle;
}

.saas-table tbody tr:last-child td {
    border-bottom: none;
}

.saas-table tbody tr:hover {
    background: #f8fafc;
}

.inline-update-form {
    display: flex;
    align-items: center;
    gap: 8px;
}

.inline-update-form select {
    width: auto;
    min-width: 140px;
    padding: 7px 10px;
    font-size: 0.8rem;
    border-radius: 8px;
}

/* Portal & Category Cards */
.level-cards-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
}

.level-card-link {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 8px;
    padding: 18px;
    border-radius: 14px;
    border: 1.5px solid var(--border-color);
    background: var(--bg-canvas);
    text-decoration: none;
    color: var(--text-primary);
    transition: all 0.18s ease;
}

.level-card-link:hover {
    border-color: var(--brand-primary);
    background: #ffffff;
    box-shadow: var(--shadow-sm);
    transform: translateY(-2px);
}

.level-card-title {
    font-size: 0.96rem;
    font-weight: 800;
}

.level-card-sub {
    font-size: 0.78rem;
    color: var(--text-muted);
}

.sector-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 16px;
}

.sector-card {
    border: 1px solid var(--border-color);
    border-radius: 16px;
    padding: 20px;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 14px;
    transition: all 0.18s ease;
}

.sector-card:hover {
    border-color: var(--brand-primary);
    box-shadow: var(--shadow-sm);
    transform: translateY(-2px);
}

.sector-head {
    display: flex;
    align-items: flex-start;
    gap: 12px;
}

.sector-icon {
    width: 40px;
    height: 40px;
    border-radius: 11px;
    background: var(--brand-primary-soft);
    color: var(--brand-primary);
    display: grid;
    place-items: center;
    flex-shrink: 0;
}

.sector-card h3 {
    font-size: 1rem;
    font-weight: 800;
    color: var(--text-primary);
    margin-bottom: 4px;
}

.sector-card p {
    font-size: 0.82rem;
    color: var(--text-secondary);
    line-height: 1.5;
}

/* Result Cards */
.scheme-result-card {
    background: #ffffff;
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    padding: 22px 24px;
    box-shadow: var(--shadow-xs);
    transition: box-shadow 0.16s ease, border-color 0.16s ease;
}

.scheme-result-card + .scheme-result-card {
    margin-top: 16px;
}

.scheme-result-card:hover {
    box-shadow: var(--shadow-sm);
    border-color: #cbd5e1;
}

.scheme-result-top {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 14px;
    flex-wrap: wrap;
    margin-bottom: 10px;
}

.scheme-result-title {
    font-size: 1.12rem;
    font-weight: 800;
    color: var(--text-primary);
    margin-top: 6px;
}

.benefit-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: var(--brand-emerald-soft);
    color: #047857;
    border: 1px solid #a7f3d0;
    padding: 6px 12px;
    border-radius: 10px;
    font-size: 0.82rem;
    font-weight: 800;
}

.docs-panel {
    background: var(--bg-canvas);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    padding: 12px 14px;
    margin: 14px 0 16px;
}

.docs-panel-title {
    font-size: 0.74rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--text-muted);
    margin-bottom: 8px;
}

.doc-chips {
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
}

.doc-chip {
    background: #ffffff;
    border: 1px solid var(--border-strong);
    color: var(--text-secondary);
    font-size: 0.77rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
}

.scheme-actions {
    display: flex;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
}

.empty-state {
    background: #ffffff;
    border: 1px dashed var(--border-strong);
    border-radius: var(--radius-lg);
    padding: 44px 24px;
    text-align: center;
    color: var(--text-muted);
}

.empty-state h3 {
    color: var(--text-primary);
    font-size: 1.05rem;
    font-weight: 800;
    margin-bottom: 6px;
}

/* Billing specifics */
.qr-card {
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.qr-frame {
    padding: 12px;
    background: #ffffff;
    border: 1px solid var(--border-color);
    border-radius: 16px;
    box-shadow: var(--shadow-xs);
    margin: 14px 0;
}

.qr-frame img {
    display: block;
    width: 180px;
    height: 180px;
    border-radius: 8px;
}

.upi-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: var(--bg-canvas);
    border: 1px solid var(--border-color);
    padding: 6px 12px;
    border-radius: 999px;
    font-size: 0.8rem;
    margin-bottom: 8px;
}

.copy-btn {
    background: var(--brand-primary-soft);
    color: var(--brand-primary);
    border: none;
    border-radius: 6px;
    padding: 3px 8px;
    font-size: 0.72rem;
    font-weight: 700;
    cursor: pointer;
}

/* Responsive Breakpoints */
@media (max-width: 1100px) {
    .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .grid-asymmetric { grid-template-columns: 1fr; }
}

@media (max-width: 900px) {
    .sidebar {
        transform: translateX(-100%);
    }
    .sidebar.open {
        transform: translateX(0);
    }
    .main-viewport {
        margin-left: 0;
    }
    .mobile-menu-btn {
        display: inline-flex;
    }
    .topbar {
        padding: 12px 16px;
    }
    .content-container {
        padding: 18px 16px 32px;
    }
    .grid-2,
    .grid-3,
    .kpi-grid-3,
    .sector-grid,
    .level-cards-grid {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 560px) {
    .kpi-grid {
        grid-template-columns: 1fr;
    }
    .hero-banner {
        padding: 22px 20px;
    }
    .hero-banner h1 {
        font-size: 1.35rem;
    }
    .card {
        padding: 18px;
    }
}
'''

SAAS_SCRIPTS = '''
<script>
(function() {
    var sidebar = document.getElementById('appSidebar');
    var backdrop = document.getElementById('sidebarBackdrop');
    var menuBtn = document.getElementById('mobileMenuBtn');

    function closeSidebar() {
        if (sidebar) sidebar.classList.remove('open');
        if (backdrop) backdrop.classList.remove('open');
    }

    if (menuBtn && sidebar && backdrop) {
        menuBtn.addEventListener('click', function() {
            sidebar.classList.toggle('open');
            backdrop.classList.toggle('open');
        });
        backdrop.addEventListener('click', closeSidebar);
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape') closeSidebar();
        });
    }

    document.querySelectorAll('[data-toggle-pw]').forEach(function(btn) {
        btn.addEventListener('click', function() {
            var target = document.getElementById(btn.getAttribute('data-toggle-pw'));
            if (!target) return;
            var isPw = target.type === 'password';
            target.type = isPw ? 'text' : 'password';
            btn.textContent = isPw ? 'Hide' : 'Show';
        });
    });

    document.querySelectorAll('[data-copy-text]').forEach(function(btn) {
        btn.addEventListener('click', function() {
            var val = btn.getAttribute('data-copy-text');
            if (navigator.clipboard && val) {
                navigator.clipboard.writeText(val).then(function() {
                    var orig = btn.textContent;
                    btn.textContent = 'Copied!';
                    setTimeout(function() { btn.textContent = orig; }, 1600);
                });
            }
        });
    });

    document.querySelectorAll('[data-filter-container]').forEach(function(container) {
        var searchInput = container.querySelector('[data-search-input]');
        var filterBtns = container.querySelectorAll('[data-filter-value]');
        var items = container.querySelectorAll('[data-filter-item]');
        var emptyNotice = container.querySelector('[data-filter-empty]');
        var activeFilter = 'ALL';

        function applyFilters() {
            var query = searchInput ? searchInput.value.trim().toLowerCase() : '';
            var visibleCount = 0;
            items.forEach(function(item) {
                var text = (item.getAttribute('data-search-text') || item.textContent || '').toLowerCase();
                var itemCat = (item.getAttribute('data-item-filter') || '');
                var matchesQuery = !query || text.indexOf(query) !== -1;
                var matchesCat = activeFilter === 'ALL' || itemCat === activeFilter;
                var show = matchesQuery && matchesCat;
                item.style.display = show ? '' : 'none';
                if (show) visibleCount++;
            });
            if (emptyNotice) {
                emptyNotice.style.display = (items.length > 0 && visibleCount === 0) ? '' : 'none';
            }
        }

        if (searchInput) {
            searchInput.addEventListener('input', applyFilters);
        }
        filterBtns.forEach(function(btn) {
            btn.addEventListener('click', function() {
                filterBtns.forEach(function(b) { b.classList.remove('active'); });
                btn.classList.add('active');
                activeFilter = btn.getAttribute('data-filter-value') || 'ALL';
                applyFilters();
            });
        });
    });
})();
</script>
'''

FONTS_HEAD = '''
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
'''

ICON_SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'
ICON_HOME = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/></svg>'
ICON_COMPASS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/></svg>'
ICON_LAYERS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>'
ICON_ADMIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>'
ICON_OFFICER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="8.5" cy="7" r="4"/><polyline points="17 11 19 13 23 9"/></svg>'
ICON_BILLING = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="1" y="4" width="22" height="16" rx="2" ry="2"/><line x1="1" y1="10" x2="23" y2="10"/></svg>'
ICON_LOGOUT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/></svg>'
ICON_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>'


def _build_shell(title, page_title, page_subtitle, active_nav, body_html, header_actions="", include_chatbot=False, chatbot_citizen_only=False):
    nav_cls = lambda key: "nav-item active" if active_nav == key else "nav-item"
    shell_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    {FONTS_HEAD}
    <title>{title} - GovAssist AI</title>
    <style>{SAAS_STYLES}
    __CHATBOT_STYLES__</style>
</head>
<body>
    <div class="app-shell">
        <div class="sidebar-backdrop" id="sidebarBackdrop"></div>
        <aside class="sidebar" id="appSidebar">
            <div>
                <div class="sidebar-tricolor"></div>
                <div class="sidebar-scroll">
                    <a href="/" class="brand-lockup">
                        <div class="brand-mark">{ICON_SHIELD}</div>
                        <div class="brand-text-wrap">
                            <span class="brand-name">GovAssist AI</span>
                            <span class="brand-sub">Civic SaaS Platform</span>
                        </div>
                    </a>

                    <div class="nav-section-label">Citizen Workspace</div>
                    <nav class="nav-list">
                        <a href="/" class="{nav_cls('hub')}">{ICON_HOME}<span>Portal Hub</span></a>
                        <a href="/citizen" class="{nav_cls('citizen')}">{ICON_COMPASS}<span>Eligibility Finder</span></a>
                        <a href="/status-tracker" class="{nav_cls('status')}">{ICON_CHECK}<span>Status Tracker</span></a>
                    </nav>

                    <div class="nav-section-label">Government Levels</div>
                    <nav class="nav-list">
                        <a href="/citizen/level/state" class="{nav_cls('level_state')}">{ICON_LAYERS}<span>State Schemes</span></a>
                        <a href="/citizen/level/central" class="{nav_cls('level_central')}">{ICON_LAYERS}<span>Central Schemes</span></a>
                        <a href="/citizen/level/both" class="{nav_cls('level_both')}">{ICON_LAYERS}<span>State &amp; Central</span></a>
                    </nav>

                    {{% if session.get('user_role') == 'admin' %}}
                    <div class="nav-section-label">Administration &amp; B2G</div>
                    <nav class="nav-list">
                        <a href="/admin" class="{nav_cls('admin')}">{ICON_ADMIN}<span>Master Schemes</span></a>
                        <a href="/officer" class="{nav_cls('officer')}">{ICON_OFFICER}<span>Officer Desk</span></a>
                        <a href="/admin/billing" class="{nav_cls('billing')}">{ICON_BILLING}<span>B2G Billing &amp; UPI</span></a>
                    </nav>
                    {{% endif %}}
                </div>
            </div>

            <div class="sidebar-footer">
                <div class="user-card">
                    <div class="user-avatar">{{{{ (session.get('user_name') or 'U')[0] | upper }}}}</div>
                    <div class="user-meta">
                        <div class="user-name">{{{{ session.get('user_name') or 'Citizen' }}}}</div>
                        <div class="user-role">{{{{ 'Super Admin' if session.get('user_role') == 'admin' else 'Citizen Account' }}}}</div>
                    </div>
                </div>
                <a href="/logout" class="logout-link">{ICON_LOGOUT}<span>Sign Out</span></a>
            </div>
        </aside>

        <div class="main-viewport">
            <header class="topbar">
                <div class="topbar-left">
                    <button type="button" class="mobile-menu-btn" id="mobileMenuBtn" aria-label="Toggle navigation">{ICON_MENU}</button>
                    <div class="page-heading-group">
                        <div class="page-title">{page_title}</div>
                        <div class="page-subtitle">{page_subtitle}</div>
                    </div>
                </div>
                <div class="topbar-actions">
                    {header_actions}
                </div>
            </header>

            <main class="content-container">
                {body_html}
            </main>
        </div>
    </div>
    __CHATBOT_HTML__
    {SAAS_SCRIPTS}
    __CHATBOT_SCRIPTS__
</body>
</html>'''
    if include_chatbot:
        cb_styles = CHATBOT_STYLES
        cb_html = CHATBOT_HTML
        cb_scripts = CHATBOT_SCRIPTS
        if chatbot_citizen_only:
            cb_styles = "{% if session.get('user_role') != 'admin' %}" + cb_styles + "{% endif %}"
            cb_html = "{% if session.get('user_role') != 'admin' %}" + cb_html + "{% endif %}"
            cb_scripts = "{% if session.get('user_role') != 'admin' %}" + cb_scripts + "{% endif %}"
        shell_html = (
            shell_html
            .replace("__CHATBOT_STYLES__", cb_styles)
            .replace("__CHATBOT_HTML__", cb_html)
            .replace("__CHATBOT_SCRIPTS__", cb_scripts)
        )
    else:
        shell_html = (
            shell_html
            .replace("__CHATBOT_STYLES__", "")
            .replace("__CHATBOT_HTML__", "")
            .replace("__CHATBOT_SCRIPTS__", "")
        )
    return shell_html


LOGIN_TEMPLATE = f'''<!DOCTYPE html>
<html lang="en">
<head>
    {FONTS_HEAD}
    <title>{{% if cat_title %}}{{{{ cat_title }}}} Login{{% else %}}Sign In{{% endif %}} - GovAssist AI</title>
    <style>
        {SAAS_STYLES}
        body.auth-body {{
            background: radial-gradient(circle at top right, #1e3a8a 0%, #0b1120 48%, #020617 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }}
        .auth-container {{
            width: 100%;
            max-width: 1000px;
            display: grid;
            grid-template-columns: 1.08fr 0.92fr;
            background: #ffffff;
            border-radius: 24px;
            overflow: hidden;
            box-shadow: 0 25px 60px rgba(2, 6, 23, 0.55);
            border: 1px solid rgba(255, 255, 255, 0.12);
        }}
        .auth-brand-pane {{
            background: linear-gradient(160deg, #0b1120 0%, #1e293b 100%);
            color: #ffffff;
            padding: 40px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            position: relative;
        }}
        .auth-tricolor {{
            height: 4px;
            border-radius: 99px;
            background: linear-gradient(90deg, #ff6b00 0%, #ffffff 50%, #16a34a 100%);
            margin-bottom: 24px;
        }}
        .auth-pill {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 5px 12px;
            border-radius: 999px;
            background: rgba(37, 99, 235, 0.2);
            border: 1px solid rgba(96, 165, 250, 0.35);
            color: #93c5fd;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            margin-bottom: 16px;
        }}
        .auth-brand-pane h1 {{
            font-size: 2rem;
            font-weight: 800;
            letter-spacing: -0.03em;
            margin-bottom: 10px;
        }}
        .auth-brand-pane p.lead {{
            color: #cbd5e1;
            font-size: 0.9rem;
            line-height: 1.6;
        }}
        .auth-stats-row {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 10px;
            margin: 24px 0;
        }}
        .auth-stat {{
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 12px;
        }}
        .auth-stat strong {{
            display: block;
            font-size: 1.15rem;
            font-weight: 800;
            color: #ffffff;
        }}
        .auth-stat span {{
            font-size: 0.7rem;
            color: #94a3b8;
            font-weight: 600;
        }}
        .auth-steps {{
            display: grid;
            gap: 10px;
            font-size: 0.82rem;
            color: #e2e8f0;
        }}
        .auth-step {{
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 10px 12px;
            border-radius: 12px;
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.07);
        }}
        .step-num {{
            width: 24px;
            height: 24px;
            border-radius: 7px;
            background: #2563eb;
            color: #ffffff;
            font-size: 0.75rem;
            font-weight: 800;
            display: grid;
            place-items: center;
            flex-shrink: 0;
        }}
        .auth-form-pane {{
            padding: 42px 38px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            background: #ffffff;
        }}
        .cat-banner {{
            background: #fff7ed;
            border: 1px solid #fed7aa;
            color: #c2410c;
            padding: 10px 14px;
            border-radius: 12px;
            font-size: 0.78rem;
            font-weight: 800;
            margin-bottom: 16px;
        }}
        .auth-form-pane h2 {{
            font-size: 1.5rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            color: var(--text-primary);
            margin-bottom: 6px;
        }}
        .auth-form-pane p.sub {{
            font-size: 0.86rem;
            color: var(--text-muted);
            margin-bottom: 22px;
        }}
        .pw-wrap {{
            position: relative;
        }}
        .pw-toggle {{
            position: absolute;
            right: 10px;
            top: 50%;
            transform: translateY(-50%);
            background: transparent;
            border: none;
            color: #64748b;
            font-size: 0.75rem;
            font-weight: 700;
            cursor: pointer;
            padding: 4px 6px;
        }}
        .auth-error {{
            background: #fef2f2;
            color: #dc2626;
            border: 1px solid #fecaca;
            padding: 10px 12px;
            border-radius: 10px;
            font-size: 0.82rem;
            font-weight: 700;
            margin-bottom: 16px;
            text-align: center;
        }}
        .auth-footer-link {{
            text-align: center;
            margin-top: 20px;
            font-size: 0.84rem;
            color: var(--text-muted);
        }}
        .auth-footer-link a {{
            color: var(--brand-primary);
            font-weight: 700;
            text-decoration: none;
        }}
        .auth-footer-link a:hover {{ text-decoration: underline; }}
        @media (max-width: 840px) {{
            .auth-container {{ grid-template-columns: 1fr; }}
            .auth-brand-pane, .auth-form-pane {{ padding: 28px 24px; }}
        }}
    </style>
</head>
<body class="auth-body">
    <div class="auth-container">
        <div class="auth-brand-pane">
            <div>
                <div class="auth-tricolor"></div>
                <span class="auth-pill">Digital Welfare Gateway</span>
                <h1>GovAssist AI</h1>
                <p class="lead">Unified civic platform for intelligent scheme eligibility discovery, document readiness, and officer-verified application tracking.</p>

                <div class="auth-stats-row">
                    <div class="auth-stat">
                        <strong class="num-tabular">{{{{ total_schemes|default(0) }}}}</strong>
                        <span>Verified Schemes</span>
                    </div>
                    <div class="auth-stat">
                        <strong class="num-tabular">{{{{ state_schemes|default(0) }}}}</strong>
                        <span>State Level</span>
                    </div>
                    <div class="auth-stat">
                        <strong class="num-tabular">{{{{ central_schemes|default(0) }}}}</strong>
                        <span>Central Level</span>
                    </div>
                </div>

                <div class="auth-steps">
                    <div class="auth-step"><span class="step-num">1</span><span>Sign in to access Citizen, Officer, or Admin workspaces</span></div>
                    <div class="auth-step"><span class="step-num">2</span><span>Match schemes with real rule-engine filtering &amp; document checklists</span></div>
                    <div class="auth-step"><span class="step-num">3</span><span>Track live verification updates and export eligibility reports</span></div>
                </div>
            </div>
            <div style="font-size:0.75rem; color:#64748b; margin-top:24px;">Encrypted Session Auth • Real-time SQLite Persistence</div>
        </div>

        <div class="auth-form-pane">
            {{% if cat_title %}}
            <div class="cat-banner">CATEGORY GATEWAY: {{{{ cat_title }}}}</div>
            <h2>{{{{ cat_title }}}} Login</h2>
            <p class="sub">Verify your credentials to enter the {{{{ cat_title }}}} portal</p>
            {{% else %}}
            <h2>Welcome back</h2>
            <p class="sub">Sign in with your citizen mobile number or administrator email</p>
            {{% endif %}}

            {{% if error %}}
            <div class="auth-error">{{{{ error }}}}</div>
            {{% endif %}}

            <form action="/login{{% if next_cat %}}?cat={{{{ next_cat }}}}{{% endif %}}" method="POST">
                {{% if next_cat %}}
                <input type="hidden" name="cat" value="{{{{ next_cat }}}}">
                {{% endif %}}
                <div class="form-group">
                    <label for="loginMobile">Mobile Number or Admin Email</label>
                    <input id="loginMobile" type="text" name="mobile" required placeholder="Enter 10-digit mobile or admin email" autocomplete="username">
                </div>
                <div class="form-group">
                    <label for="loginPassword">Password</label>
                    <div class="pw-wrap">
                        <input id="loginPassword" type="password" name="password" required placeholder="Enter your password" autocomplete="current-password">
                        <button type="button" class="pw-toggle" data-toggle-pw="loginPassword">Show</button>
                    </div>
                </div>
                <button type="submit" class="btn btn-saffron btn-lg btn-block" style="margin-top:8px;">
                    {{% if cat_title %}}Continue to {{{{ cat_title }}}}{{% else %}}Sign In to Portal Hub{{% endif %}}
                </button>
            </form>

            <div class="auth-footer-link">
                New citizen? <a href="/signup">Create a free citizen account</a>
            </div>
        </div>
    </div>
    {SAAS_SCRIPTS}
</body>
</html>'''


SIGNUP_TEMPLATE = f'''<!DOCTYPE html>
<html lang="en">
<head>
    {FONTS_HEAD}
    <title>Create Citizen Account - GovAssist AI</title>
    <style>
        {SAAS_STYLES}
        body.auth-body {{
            background: radial-gradient(circle at top right, #1e3a8a 0%, #0b1120 48%, #020617 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }}
        .auth-container {{
            width: 100%;
            max-width: 960px;
            display: grid;
            grid-template-columns: 1fr 1fr;
            background: #ffffff;
            border-radius: 24px;
            overflow: hidden;
            box-shadow: 0 25px 60px rgba(2, 6, 23, 0.55);
        }}
        .auth-brand-pane {{
            background: linear-gradient(160deg, #0b1120 0%, #1e293b 100%);
            color: #ffffff;
            padding: 40px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}
        .auth-tricolor {{
            height: 4px;
            border-radius: 99px;
            background: linear-gradient(90deg, #ff6b00 0%, #ffffff 50%, #16a34a 100%);
            margin-bottom: 24px;
        }}
        .auth-pill {{
            display: inline-flex;
            padding: 5px 12px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.16);
            border: 1px solid rgba(52, 211, 153, 0.35);
            color: #6ee7b7;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            margin-bottom: 16px;
        }}
        .auth-brand-pane h1 {{ font-size: 1.9rem; font-weight: 800; margin-bottom: 10px; }}
        .auth-brand-pane p.lead {{ color: #cbd5e1; font-size: 0.9rem; line-height: 1.6; margin-bottom: 22px; }}
        .benefit-list {{ display: grid; gap: 10px; font-size: 0.84rem; color: #e2e8f0; }}
        .benefit-row {{
            padding: 11px 14px;
            border-radius: 12px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.08);
        }}
        .auth-form-pane {{
            padding: 42px 38px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }}
        .auth-form-pane h2 {{ font-size: 1.5rem; font-weight: 800; margin-bottom: 6px; }}
        .auth-form-pane p.sub {{ font-size: 0.86rem; color: var(--text-muted); margin-bottom: 22px; }}
        .pw-wrap {{ position: relative; }}
        .pw-toggle {{
            position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
            background: transparent; border: none; color: #64748b; font-size: 0.75rem; font-weight: 700; cursor: pointer;
        }}
        .auth-error {{
            background: #fef2f2; color: #dc2626; border: 1px solid #fecaca;
            padding: 10px 12px; border-radius: 10px; font-size: 0.82rem; font-weight: 700;
            margin-bottom: 16px; text-align: center;
        }}
        .auth-footer-link {{ text-align: center; margin-top: 20px; font-size: 0.84rem; color: var(--text-muted); }}
        .auth-footer-link a {{ color: var(--brand-primary); font-weight: 700; text-decoration: none; }}
        @media (max-width: 820px) {{
            .auth-container {{ grid-template-columns: 1fr; }}
            .auth-brand-pane, .auth-form-pane {{ padding: 28px 24px; }}
        }}
    </style>
</head>
<body class="auth-body">
    <div class="auth-container">
        <div class="auth-brand-pane">
            <div>
                <div class="auth-tricolor"></div>
                <span class="auth-pill">Citizen Onboarding</span>
                <h1>Join GovAssist AI</h1>
                <p class="lead">Create your citizen account in seconds to discover eligible State and Central welfare schemes tailored to your profile.</p>
                <div class="benefit-list">
                    <div class="benefit-row"><strong>{{{{ total_schemes|default(0) }}}} Verified Schemes</strong> — State &amp; Central programs</div>
                    <div class="benefit-row"><strong>Instant Document Checklists</strong> — Know exact paperwork before applying</div>
                    <div class="benefit-row"><strong>Live Status Tracking</strong> — Real-time updates from Verification Officers</div>
                </div>
            </div>
            <div style="font-size:0.75rem; color:#64748b; margin-top:24px;">Official Citizen Portal • Tamil Nadu &amp; Central India</div>
        </div>

        <div class="auth-form-pane">
            <h2>Create Citizen Account</h2>
            <p class="sub">Register your profile to check scheme eligibility and submit applications</p>

            {{% if error %}}
            <div class="auth-error">{{{{ error }}}}</div>
            {{% endif %}}

            <form action="/signup" method="POST">
                <div class="form-group">
                    <label for="signupName">Full Name</label>
                    <input id="signupName" type="text" name="name" required placeholder="Enter your full name">
                </div>
                <div class="form-group">
                    <label for="signupMobile">Mobile Number</label>
                    <input id="signupMobile" type="text" name="mobile" required placeholder="10-digit mobile number">
                </div>
                <div class="form-group">
                    <label for="signupPassword">Password</label>
                    <div class="pw-wrap">
                        <input id="signupPassword" type="password" name="password" required placeholder="Create a secure password">
                        <button type="button" class="pw-toggle" data-toggle-pw="signupPassword">Show</button>
                    </div>
                </div>
                <button type="submit" class="btn btn-saffron btn-lg btn-block" style="margin-top:8px;">Create Account</button>
            </form>

            <div class="auth-footer-link">
                Already registered? <a href="/login">Back to Sign In</a>
            </div>
        </div>
    </div>
    {SAAS_SCRIPTS}
</body>
</html>'''


HUB_BODY = '''
<section class="hero-banner">
    <div>
        <span class="hero-eyebrow">Unified Welfare Command Center</span>
        <h1>Welcome back, {{ session.get('user_name') or 'Citizen' }}</h1>
        <p>Discover State and Central Government welfare schemes matched to your household profile, review required documents, and track live verification status.</p>
    </div>
    <div class="hero-cta-group">
        <a href="/citizen" class="btn btn-saffron btn-lg">Launch Eligibility Finder</a>
        <a href="/status-tracker" class="btn btn-outline btn-lg" style="background:rgba(255,255,255,0.1); color:#ffffff; border-color:rgba(255,255,255,0.22);">My Applications</a>
    </div>
</section>

<div class="kpi-grid section-gap">
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Active Schemes</span>
            <span class="kpi-icon blue">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
            </span>
        </div>
        <div class="kpi-value">{{ metrics.total_schemes }}</div>
        <div class="kpi-meta">Live in database catalog</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">State Schemes</span>
            <span class="kpi-icon saffron">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
            </span>
        </div>
        <div class="kpi-value">{{ metrics.state_schemes }}</div>
        <div class="kpi-meta">Tamil Nadu welfare schemes</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Central Schemes</span>
            <span class="kpi-icon indigo">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>
            </span>
        </div>
        <div class="kpi-value">{{ metrics.central_schemes }}</div>
        <div class="kpi-meta">All-India flagship schemes</div>
    </div>
    <div class="kpi-card highlight-emerald">
        <div class="kpi-top">
            <span class="kpi-label">{% if session.get('user_role') == 'admin' %}Platform Applications{% else %}Your Applications{% endif %}</span>
            <span class="kpi-icon emerald">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>
            </span>
        </div>
        <div class="kpi-value">{% if session.get('user_role') == 'admin' %}{{ metrics.total_apps }}{% else %}{{ metrics.user_apps_total }}{% endif %}</div>
        <div class="kpi-meta">{% if session.get('user_role') == 'admin' %}{{ metrics.approved_apps }} approved across portal{% else %}{{ metrics.user_apps_approved }} approved • {{ metrics.user_apps_pending }} active{% endif %}</div>
    </div>
</div>

<div class="grid-2 section-gap">
    <div class="card">
        <div class="card-header">
            <div>
                <h2 class="card-title">Government Level Distribution</h2>
                <p class="card-desc">Live breakdown of State vs Central schemes in database</p>
            </div>
            <span class="badge badge-blue">Real-Time DB</span>
        </div>
        <div class="chart-box">
            <div class="donut-wrap">
                <svg viewBox="0 0 36 36" width="156" height="156" style="transform: rotate(-90deg);">
                    <circle cx="18" cy="18" r="15.915" fill="transparent" stroke="#e2e8f0" stroke-width="3.6"></circle>
                    <circle cx="18" cy="18" r="15.915" fill="transparent" stroke="#4f46e5" stroke-width="3.6"
                            stroke-dasharray="{{ metrics.central_pct }} {{ 100 - metrics.central_pct }}" stroke-dashoffset="0"></circle>
                    <circle cx="18" cy="18" r="15.915" fill="transparent" stroke="#ea580c" stroke-width="3.6"
                            stroke-dasharray="{{ metrics.state_pct }} {{ 100 - metrics.state_pct }}" stroke-dashoffset="-{{ metrics.central_pct }}"></circle>
                </svg>
                <div class="donut-center">
                    <strong class="num-tabular">{{ metrics.total_schemes }}</strong>
                    <span>Total Schemes</span>
                </div>
            </div>
            <div class="chart-legend">
                <div class="legend-row">
                    <span class="legend-left"><span class="legend-dot" style="background:#4f46e5;"></span>Central Govt</span>
                    <span class="legend-val">{{ metrics.central_schemes }} ({{ metrics.central_pct }}%)</span>
                </div>
                <div class="legend-row">
                    <span class="legend-left"><span class="legend-dot" style="background:#ea580c;"></span>State Govt</span>
                    <span class="legend-val">{{ metrics.state_schemes }} ({{ metrics.state_pct }}%)</span>
                </div>
                <div class="legend-row">
                    <span class="legend-left"><span class="legend-dot" style="background:#059669;"></span>Total Applications</span>
                    <span class="legend-val">{{ metrics.total_apps }}</span>
                </div>
            </div>
        </div>
    </div>

    <div class="card">
        <div class="card-header">
            <div>
                <h2 class="card-title">Scheme Coverage by Portal Sector</h2>
                <p class="card-desc">Live sector counts matched from active schemes table</p>
            </div>
            <a href="/citizen" class="btn btn-outline btn-sm">Explore All</a>
        </div>
        <div class="bar-list">
            {% for cat in metrics.top_categories %}
            <div>
                <div class="bar-item-head">
                    <span>{{ cat.name }}</span>
                    <span class="num-tabular">{{ cat.count }} schemes</span>
                </div>
                <div class="bar-track">
                    <div class="bar-fill {{ cat.color }}" style="width: {{ cat.pct }}%;"></div>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</div>

<div class="card section-gap">
    <div class="card-header">
        <div>
            <h2 class="card-title">Official Workspaces &amp; Quick Actions</h2>
            <p class="card-desc">Jump directly to eligibility discovery, level filters, or application tracking</p>
        </div>
    </div>
    <div class="grid-3">
        <div class="sector-card">
            <div>
                <span class="badge badge-saffron" style="margin-bottom:10px;">Citizen Workspace</span>
                <h3>Common Eligibility Portal</h3>
                <p>Enter your personal, income, and occupation profile once to match across all {{ metrics.total_schemes }} State &amp; Central schemes.</p>
            </div>
            <a href="/citizen" class="btn btn-saffron btn-block">Open Citizen Portal</a>
        </div>

        <div class="sector-card">
            <div>
                <span class="badge badge-blue" style="margin-bottom:10px;">Status &amp; Verification</span>
                <h3>Application Tracker</h3>
                <p>Monitor Submitted, Under Review, Approved, and Rejected applications in real time with full scheme benefit details.</p>
            </div>
            <a href="/status-tracker" class="btn btn-primary btn-block">View Status Tracker</a>
        </div>

        <div class="sector-card">
            <div>
                <span class="badge badge-indigo" style="margin-bottom:10px;">Level Shortcuts</span>
                <h3>State &amp; Central Filters</h3>
                <p>Quickly filter schemes by Tamil Nadu State Government, Central Government, or Combined eligibility.</p>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
                <a href="/citizen/level/state" class="btn btn-outline btn-sm" style="flex:1;">State</a>
                <a href="/citizen/level/central" class="btn btn-outline btn-sm" style="flex:1;">Central</a>
                <a href="/citizen/level/both" class="btn btn-dark btn-sm" style="flex:1;">Both</a>
            </div>
        </div>
    </div>

    {% if session.get('user_role') == 'admin' %}
    <div style="margin-top:18px; padding-top:18px; border-top:1px solid var(--border-color);">
        <div style="font-size:0.76rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em; color:var(--text-muted); margin-bottom:12px;">Administrator &amp; Officer Portals</div>
        <div class="grid-3">
            <a href="/admin" class="level-card-link">
                <span class="badge badge-indigo" style="width:fit-content;">Super Admin</span>
                <span class="level-card-title">Master Scheme Registry</span>
                <span class="level-card-sub">Add, audit, and manage all {{ metrics.total_schemes }} welfare schemes</span>
            </a>
            <a href="/officer" class="level-card-link">
                <span class="badge badge-emerald" style="width:fit-content;">Officer Desk</span>
                <span class="level-card-title">Verification Queue</span>
                <span class="level-card-sub">Review &amp; update {{ metrics.total_apps }} citizen applications</span>
            </a>
            <a href="/admin/billing" class="level-card-link">
                <span class="badge badge-blue" style="width:fit-content;">B2G SaaS</span>
                <span class="level-card-title">Billing &amp; UPI Settlement</span>
                <span class="level-card-sub">Subscription settings, QR pay &amp; settlement history</span>
            </a>
        </div>
    </div>
    {% endif %}
</div>
'''

HUB_TEMPLATE = _build_shell(
    "Portal Hub",
    "Portal Command Hub",
    "Unified welfare eligibility, document readiness, and verification overview",
    "hub",
    HUB_BODY,
    '<a href="/citizen" class="btn btn-primary btn-sm">Check Eligibility</a>',
    include_chatbot=True,
    chatbot_citizen_only=True
)


FORM_BODY = '''
<div class="card">
    <div class="card-header">
        <div>
            <h2 class="card-title">1. Choose Government Level</h2>
            <p class="card-desc">Filter directly by State Government, Central Government, or evaluate both levels together.</p>
        </div>
        <span class="badge badge-blue">Quick Level Gateways</span>
    </div>
    <div class="level-cards-grid">
        <a href="/citizen/level/state" class="level-card-link">
            <span class="badge badge-saffron" style="width:fit-content;">STATE ONLY</span>
            <span class="level-card-title">State Government Schemes</span>
            <span class="level-card-sub">Tamil Nadu State Welfare &amp; Subsidies</span>
        </a>
        <a href="/citizen/level/central" class="level-card-link">
            <span class="badge badge-indigo" style="width:fit-content;">CENTRAL ONLY</span>
            <span class="level-card-title">Central Government Schemes</span>
            <span class="level-card-sub">All-India Flagship Programs &amp; Grants</span>
        </a>
        <a href="/citizen/level/both" class="level-card-link">
            <span class="badge badge-emerald" style="width:fit-content;">STATE &amp; CENTRAL</span>
            <span class="level-card-title">Combined Assessment</span>
            <span class="level-card-sub">Evaluate State and Central Schemes Together</span>
        </a>
    </div>
</div>

<div class="card section-gap">
    <div class="card-header">
        <div>
            <h2 class="card-title">2. Citizen Welfare Eligibility Assessment (All Schemes)</h2>
            <p class="card-desc">Complete your demographic, income, and occupation details to discover every scheme you qualify for.</p>
        </div>
        <span class="badge badge-saffron">Full Rule Engine</span>
    </div>

    <form action="/check-eligibility" method="POST">
        <input type="hidden" name="level_filter" value="ALL">

        <div class="form-section-title">1. Personal Details</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Full Name</label>
                <input type="text" name="name" required placeholder="e.g. Kumar Vel">
            </div>
            <div class="form-group">
                <label>Age</label>
                <input type="number" name="age" required placeholder="e.g. 22">
            </div>
        </div>
        <div class="grid-2">
            <div class="form-group">
                <label>Gender</label>
                <select name="gender">
                    <option value="Male">Male</option>
                    <option value="Female">Female</option>
                    <option value="Other">Other</option>
                </select>
            </div>
            <div class="form-group">
                <label>Mobile Number</label>
                <input type="text" name="mobile" required placeholder="10-digit mobile number">
            </div>
        </div>

        <div class="form-section-title">2. Location Details</div>
        <div class="grid-2">
            <div class="form-group">
                <label>State</label>
                <select name="state">
                    <option value="Tamil Nadu">Tamil Nadu</option>
                    <option value="Other">Other State</option>
                </select>
            </div>
            <div class="form-group">
                <label>District</label>
                <input type="text" name="district" required placeholder="e.g. Chennai / Madurai">
            </div>
        </div>

        <div class="form-section-title">3. Family &amp; Income Details</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Annual Family Income (₹)</label>
                <input type="number" name="income" required placeholder="e.g. 72000">
            </div>
            <div class="form-group">
                <label>Ration Card Category</label>
                <select name="ration_card">
                    <option value="PHH">PHH (Priority / Rice)</option>
                    <option value="NPHH">NPHH (No Rice)</option>
                    <option value="AAY">AAY (Antyodaya)</option>
                    <option value="None">None</option>
                </select>
            </div>
        </div>

        <div class="form-section-title">4. Occupation &amp; Land Details</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Primary Occupation</label>
                <select name="occupation">
                    <option value="Student">Student</option>
                    <option value="Farmer">Farmer / Agriculture</option>
                    <option value="Business Owner">Business Owner</option>
                    <option value="Private Employee">Private Employee</option>
                    <option value="Unemployed">Unemployed</option>
                    <option value="Daily Wage Worker">Daily Wage Worker</option>
                    <option value="Homemaker">Homemaker</option>
                </select>
            </div>
            <div class="form-group">
                <label>Agricultural Land Ownership?</label>
                <select name="land_owner">
                    <option value="No">No</option>
                    <option value="Yes">Yes</option>
                </select>
            </div>
        </div>

        <button type="submit" class="btn btn-saffron btn-lg btn-block" style="margin-top:14px;">Search All Matching Schemes</button>
    </form>
</div>

<div class="card section-gap">
    <div class="card-header">
        <div>
            <h2 class="card-title">3. Explore Focused Sector Portals</h2>
            <p class="card-desc">Choose a specialized category gateway to verify sector-specific eligibility.</p>
        </div>
        <span class="badge badge-slate">8 Sector Gateways</span>
    </div>

    <div class="sector-grid">
        <div class="sector-card">
            <div class="sector-head">
                <div class="sector-icon"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg></div>
                <div>
                    <h3>Education &amp; Youth Schemes</h3>
                    <p>Scholarships, student stipends, skill training, and higher education support.</p>
                </div>
            </div>
            <a href="/citizen/category/education" class="btn btn-dark btn-sm">Check Education Schemes</a>
        </div>

        <div class="sector-card">
            <div class="sector-head">
                <div class="sector-icon" style="background:#ecfdf5; color:#059669;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg></div>
                <div>
                    <h3>Agriculture &amp; Farmer Schemes</h3>
                    <p>Income support, crop insurance, farmer pension, and land-linked schemes.</p>
                </div>
            </div>
            <a href="/citizen/category/agriculture" class="btn btn-dark btn-sm">Check Agriculture Schemes</a>
        </div>

        <div class="sector-card">
            <div class="sector-head">
                <div class="sector-icon" style="background:#eef2ff; color:#4f46e5;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg></div>
                <div>
                    <h3>Business &amp; MSME Schemes</h3>
                    <p>Enterprise loans, capital subsidies, micro credit, and youth employment support.</p>
                </div>
            </div>
            <a href="/citizen/category/business" class="btn btn-dark btn-sm">Check Business Schemes</a>
        </div>

        <div class="sector-card">
            <div class="sector-head">
                <div class="sector-icon" style="background:#fef2f2; color:#dc2626;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg></div>
                <div>
                    <h3>Health &amp; Social Welfare Schemes</h3>
                    <p>Medical insurance, pension, maternity care, housing, and social welfare schemes.</p>
                </div>
            </div>
            <a href="/citizen/category/welfare" class="btn btn-dark btn-sm">Check Health &amp; Welfare Schemes</a>
        </div>

        <div class="sector-card">
            <div class="sector-head">
                <div class="sector-icon" style="background:#fff7ed; color:#ea580c;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg></div>
                <div>
                    <h3>Women &amp; Child Welfare Schemes</h3>
                    <p>Women stipends, maternity support, girl child welfare, and women savings schemes.</p>
                </div>
            </div>
            <a href="/citizen/category/women" class="btn btn-dark btn-sm">Check Women &amp; Child Schemes</a>
        </div>

        <div class="sector-card">
            <div class="sector-head">
                <div class="sector-icon" style="background:#fffbeb; color:#d97706;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg></div>
                <div>
                    <h3>Senior Citizen &amp; Pension Schemes</h3>
                    <p>Old age pension, monthly retirement pension, and unorganised worker pension schemes.</p>
                </div>
            </div>
            <a href="/citizen/category/seniors" class="btn btn-dark btn-sm">Check Senior &amp; Pension Schemes</a>
        </div>

        <div class="sector-card">
            <div class="sector-head">
                <div class="sector-icon" style="background:#f0fdfa; color:#0d9488;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg></div>
                <div>
                    <h3>Housing &amp; Rooftop Energy Schemes</h3>
                    <p>Affordable housing subsidies and rooftop solar panel subsidy schemes.</p>
                </div>
            </div>
            <a href="/citizen/category/housing" class="btn btn-dark btn-sm">Check Housing &amp; Energy Schemes</a>
        </div>

        <div class="sector-card">
            <div class="sector-head">
                <div class="sector-icon" style="background:#f5f3ff; color:#7c3aed;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 8v8M8 12h8"/></svg></div>
                <div>
                    <h3>Differently Abled &amp; Special Welfare</h3>
                    <p>Personal assistance allowance, UDID-linked support, and special welfare schemes.</p>
                </div>
            </div>
            <a href="/citizen/category/special" class="btn btn-dark btn-sm">Check Special Welfare Schemes</a>
        </div>
    </div>
</div>
'''

FORM_TEMPLATE = _build_shell(
    "Citizen Portal",
    "Citizen Eligibility Portal",
    "Discover matching State & Central welfare schemes across 8 sectors",
    "citizen",
    FORM_BODY,
    '<a href="/status-tracker" class="btn btn-outline btn-sm">Status Tracker</a>',
    include_chatbot=True
)


CATEGORY_BODY = '''
<div class="card">
    <div class="card-header">
        <div>
            <span class="badge badge-saffron" style="margin-bottom:8px;">{{ cat_label }}</span>
            <h2 class="card-title" style="font-size:1.35rem;">{{ cat_title }}</h2>
            <p class="card-desc">{{ cat_desc }}</p>
        </div>
        <a href="/citizen" class="btn btn-outline btn-sm">← All Categories</a>
    </div>

    <form action="/check-eligibility" method="POST">
        <input type="hidden" name="category_slug" value="{{ cat_slug }}">
        <input type="hidden" name="level_filter" value="ALL">

        <div class="form-section-title">Basic Eligibility Details</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Age</label>
                <input type="number" name="age" required placeholder="e.g. 21">
            </div>
            <div class="form-group">
                <label>Gender</label>
                <select name="gender">
                    <option value="Female">Female</option>
                    <option value="Male">Male</option>
                    <option value="Other">Other</option>
                </select>
            </div>
        </div>
        <div class="grid-2">
            <div class="form-group">
                <label>Annual Family Income (₹)</label>
                <input type="number" name="income" required placeholder="e.g. 72000">
            </div>
            <div class="form-group">
                <label>Occupation</label>
                <select name="occupation">
                    <option value="{{ default_occupation }}" selected>{{ default_occupation }}</option>
                    <option value="Student">Student</option>
                    <option value="Farmer">Farmer</option>
                    <option value="Business Owner">Business Owner</option>
                    <option value="Homemaker">Homemaker</option>
                    <option value="Unemployed">Unemployed</option>
                    <option value="Any">Any</option>
                </select>
            </div>
        </div>
        <div class="form-group">
            <label>Agricultural Land Ownership?</label>
            <select name="land_owner">
                <option value="No">No</option>
                <option value="Yes">Yes</option>
            </select>
        </div>

        {% if cat_slug == 'education' %}
        <div class="form-section-title">Academic &amp; Student Profile (Optional)</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Course Level</label>
                <select name="course_level">
                    <option value="">Select Level</option>
                    <option value="School">School (Class 1–12)</option>
                    <option value="UG">Undergraduate (UG)</option>
                    <option value="PG">Postgraduate / Research</option>
                    <option value="Diploma / ITI">Diploma / ITI / Skill</option>
                </select>
            </div>
            <div class="form-group">
                <label>First Graduate in Family?</label>
                <select name="first_graduate">
                    <option value="">Prefer not to say</option>
                    <option value="Yes">Yes</option>
                    <option value="No">No</option>
                </select>
            </div>
        </div>
        {% elif cat_slug == 'agriculture' %}
        <div class="form-section-title">Farm &amp; Land Profile (Optional)</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Ownership Type</label>
                <select name="ownership_type">
                    <option value="">Select Ownership</option>
                    <option value="Patta Owner">Patta Owner</option>
                    <option value="Tenant Farmer">Tenant Farmer</option>
                </select>
            </div>
            <div class="form-group">
                <label>Land Holding (Acres)</label>
                <input type="text" name="land_acres" placeholder="e.g. 2.5">
            </div>
        </div>
        {% elif cat_slug == 'business' %}
        <div class="form-section-title">Enterprise &amp; MSME Details (Optional)</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Business Stage</label>
                <select name="business_stage">
                    <option value="">Select Stage</option>
                    <option value="Idea / New Venture">Idea / New Venture</option>
                    <option value="Existing MSME">Existing MSME</option>
                </select>
            </div>
            <div class="form-group">
                <label>Udyam Registration</label>
                <select name="udyam_status">
                    <option value="">Select Status</option>
                    <option value="Registered">Registered</option>
                    <option value="Not Registered">Not Registered</option>
                </select>
            </div>
        </div>
        {% elif cat_slug == 'women' %}
        <div class="form-section-title">Women &amp; Child Details (Optional)</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Maternity Status</label>
                <select name="maternity_status">
                    <option value="">Select Status</option>
                    <option value="Expectant Mother">Expectant Mother</option>
                    <option value="Not Applicable">Not Applicable</option>
                </select>
            </div>
            <div class="form-group">
                <label>Marital Status</label>
                <select name="marital_status">
                    <option value="">Select Status</option>
                    <option value="Unmarried">Unmarried</option>
                    <option value="Married">Married</option>
                    <option value="Widow / Single Parent">Widow / Single Parent</option>
                </select>
            </div>
        </div>
        {% elif cat_slug == 'seniors' %}
        <div class="form-section-title">Pension &amp; Senior Care (Optional)</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Existing Govt Pension?</label>
                <select name="existing_pension">
                    <option value="">Select</option>
                    <option value="No">No</option>
                    <option value="Yes">Yes</option>
                </select>
            </div>
            <div class="form-group">
                <label>Primary Support Need</label>
                <select name="senior_need">
                    <option value="">Select</option>
                    <option value="Monthly Old Age Pension">Monthly Old Age Pension</option>
                    <option value="Contributory Retirement Pension">Contributory Retirement Pension</option>
                </select>
            </div>
        </div>
        {% elif cat_slug == 'housing' %}
        <div class="form-section-title">Property &amp; Solar Details (Optional)</div>
        <div class="grid-2">
            <div class="form-group">
                <label>Own Residential Plot / Roof?</label>
                <select name="has_plot">
                    <option value="">Select</option>
                    <option value="Yes">Yes</option>
                    <option value="No">No</option>
                </select>
            </div>
            <div class="form-group">
                <label>Primary Requirement</label>
                <select name="housing_need">
                    <option value="">Select</option>
                    <option value="New House / Subsidy">New House / Subsidy</option>
                    <option value="Rooftop Solar Subsidy">Rooftop Solar Subsidy</option>
                </select>
            </div>
        </div>
        {% elif cat_slug == 'special' %}
        <div class="form-section-title">UDID &amp; Special Welfare (Optional)</div>
        <div class="grid-2">
            <div class="form-group">
                <label>UDID Card Available?</label>
                <select name="udid_available">
                    <option value="">Select</option>
                    <option value="Yes">Yes</option>
                    <option value="No">No</option>
                </select>
            </div>
            <div class="form-group">
                <label>Assistance Type</label>
                <select name="special_need">
                    <option value="">Select</option>
                    <option value="Monthly Allowance">Monthly Allowance</option>
                    <option value="Assistive Devices / Support">Assistive Devices / Support</option>
                </select>
            </div>
        </div>
        {% endif %}

        <button type="submit" class="btn btn-saffron btn-lg btn-block" style="margin-top:12px;">Check {{ cat_label }} Schemes</button>
    </form>
</div>
'''

CATEGORY_FORM_TEMPLATE = _build_shell(
    "{{ cat_title }}",
    "{{ cat_title }}",
    "Category-focused eligibility verification gateway",
    "citizen",
    CATEGORY_BODY,
    '<a href="/citizen" class="btn btn-outline btn-sm">Common Eligibility</a>',
    include_chatbot=True
)


LEVEL_BODY = '''
<div class="card" style="max-width: 760px; margin: 0 auto;">
    <div class="card-header">
        <div>
            <div style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:10px;">
                <span class="badge badge-saffron">{{ badge_en }}</span>
                <span class="badge badge-slate">{{ badge_ta }}</span>
            </div>
            <h2 class="card-title" style="font-size:1.35rem;">{{ title_en }}</h2>
            <p class="card-desc">{{ desc_en }}</p>
            <p style="font-size:0.8rem; color:#64748b; margin-top:4px;">{{ title_ta }} — {{ desc_ta }}</p>
        </div>
        <a href="/citizen" class="btn btn-outline btn-sm">← Back</a>
    </div>

    <form action="/check-eligibility" method="POST">
        <input type="hidden" name="level_filter" value="{{ db_level }}">
        <div class="grid-2">
            <div class="form-group">
                <label>Age</label>
                <input type="number" name="age" required placeholder="e.g. 24">
            </div>
            <div class="form-group">
                <label>Gender</label>
                <select name="gender">
                    <option value="Male">Male</option>
                    <option value="Female">Female</option>
                    <option value="Other">Other</option>
                </select>
            </div>
        </div>
        <div class="grid-2">
            <div class="form-group">
                <label>Annual Family Income (₹)</label>
                <input type="number" name="income" required placeholder="e.g. 80000">
            </div>
            <div class="form-group">
                <label>Occupation</label>
                <select name="occupation">
                    <option value="Any">Any</option>
                    <option value="Student">Student</option>
                    <option value="Farmer">Farmer</option>
                    <option value="Business Owner">Business Owner</option>
                    <option value="Homemaker">Homemaker</option>
                    <option value="Unemployed">Unemployed</option>
                </select>
            </div>
        </div>
        <div class="form-group">
            <label>Agricultural Land Ownership?</label>
            <select name="land_owner">
                <option value="No">No</option>
                <option value="Yes">Yes</option>
            </select>
        </div>
        <button type="submit" class="btn btn-saffron btn-lg btn-block" style="margin-top:10px;">Find Matching Schemes</button>
    </form>
</div>
'''

LEVEL_FORM_TEMPLATE = _build_shell(
    "{{ title_en }}",
    "{{ title_en }}",
    "Government-level filtered eligibility evaluation",
    "level_{{ level_slug }}",
    LEVEL_BODY,
    '<a href="/citizen" class="btn btn-outline btn-sm">All Portals</a>',
    include_chatbot=True
)


RESULT_BODY = '''
<div class="card">
    <div class="card-header" style="margin-bottom:0;">
        <div>
            <span class="badge badge-emerald" style="margin-bottom:8px;">Eligibility Match Complete</span>
            <h2 class="card-title" style="font-size:1.35rem;">Matched Welfare Schemes ({{ matched_count }})</h2>
            <p class="card-desc">Active Scope: <strong>{{ scope_label }}</strong></p>
        </div>
        <div style="display:flex; gap:10px; flex-wrap:wrap;">
            <a href="/download-report" class="btn btn-emerald">Download Report (.TXT)</a>
            <a href="/citizen" class="btn btn-outline">Check Again</a>
        </div>
    </div>
</div>

<div class="section-gap" data-filter-container>
    {% if matched_items %}
    <div class="card" style="padding:16px 20px; margin-bottom:18px;">
        <div class="table-toolbar" style="margin-bottom:0;">
            <div class="search-box">
                ''' + ICON_SEARCH + '''
                <input type="text" data-search-input placeholder="Search matched schemes, benefits, or documents...">
            </div>
            <div class="filter-pills">
                <button type="button" class="filter-pill active" data-filter-value="ALL">All ({{ matched_count }})</button>
                <button type="button" class="filter-pill" data-filter-value="State">State Govt</button>
                <button type="button" class="filter-pill" data-filter-value="Central">Central Govt</button>
            </div>
        </div>
    </div>

    {% for item in matched_items %}
    {% set s = item.scheme %}
    <div class="scheme-result-card" data-filter-item data-item-filter="{{ s[3] }}" data-search-text="{{ s[1] }} {{ s[2] }} {{ s[3] }} {{ s[5] }} {{ item.documents | join(' ') }}">
        <div class="scheme-result-top">
            <div>
                <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                    <span class="badge {% if s[3] == 'State' %}badge-saffron{% else %}badge-indigo{% endif %}">{{ s[3] }} Govt</span>
                    <span class="badge badge-slate">{{ s[2] }}</span>
                </div>
                <h3 class="scheme-result-title">{{ s[1] }}</h3>
            </div>
            <div class="benefit-pill">{{ s[5] }}</div>
        </div>

        <div class="docs-panel">
            <div class="docs-panel-title">Required Documents Checklist</div>
            <div class="doc-chips">
                {% for doc in item.documents %}
                <span class="doc-chip">{{ doc }}</span>
                {% endfor %}
            </div>
        </div>

        <div class="scheme-actions">
            <form action="/apply-scheme" method="POST" style="display:inline;">
                <input type="hidden" name="scheme_id" value="{{ s[0] }}">
                <button type="submit" class="btn btn-saffron">Apply Scheme</button>
            </form>
            <a href="{{ item.portal_url }}" target="_blank" rel="noopener noreferrer" class="btn btn-outline">
                Official Gov Portal ↗
            </a>
        </div>
    </div>
    {% endfor %}

    <div class="empty-state" data-filter-empty style="display:none; margin-top:16px;">
        <h3>No schemes match your filter</h3>
        <p>Try clearing the search box or switching the government level filter.</p>
    </div>
    {% else %}
    <div class="empty-state">
        <h3>No matching schemes found</h3>
        <p style="margin-bottom:16px;">No schemes matched your entered profile criteria. Adjust age, income, or sector and try again.</p>
        <a href="/citizen" class="btn btn-primary">Modify Eligibility Criteria</a>
    </div>
    {% endif %}
</div>
'''

RESULT_TEMPLATE = _build_shell(
    "Eligible Schemes",
    "Eligibility Results",
    "{{ matched_count }} schemes matched for {{ scope_label }}",
    "citizen",
    RESULT_BODY,
    '<a href="/download-report" class="btn btn-emerald btn-sm">Export Report</a>',
    include_chatbot=True
)


STATUS_BODY = '''
<div class="kpi-grid">
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Total Applications</span>
            <span class="kpi-icon blue"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg></span>
        </div>
        <div class="kpi-value">{{ status_summary.total|default(apps|length) }}</div>
        <div class="kpi-meta">Submitted under your account</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Submitted</span>
            <span class="kpi-icon indigo"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 16 12 14 15 10 15 8 12 2 12"/></svg></span>
        </div>
        <div class="kpi-value">{{ status_summary.submitted|default(0) }}</div>
        <div class="kpi-meta">Awaiting officer review</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Under Review</span>
            <span class="kpi-icon amber"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg></span>
        </div>
        <div class="kpi-value">{{ status_summary.under_review|default(0) }}</div>
        <div class="kpi-meta">Being verified by desk</div>
    </div>
    <div class="kpi-card highlight-emerald">
        <div class="kpi-top">
            <span class="kpi-label">Approved</span>
            <span class="kpi-icon emerald"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></span>
        </div>
        <div class="kpi-value">{{ status_summary.approved|default(0) }}</div>
        <div class="kpi-meta">Cleared for benefit disbursal</div>
    </div>
</div>

<div class="card section-gap" data-filter-container>
    <div class="card-header">
        <div>
            <h2 class="card-title">Application Status Ledger</h2>
            <p class="card-desc">Track every scheme application and its live officer verification status</p>
        </div>
        <a href="/citizen" class="btn btn-primary btn-sm">+ Find More Schemes</a>
    </div>

    <div class="table-toolbar">
        <div class="search-box">
            ''' + ICON_SEARCH + '''
            <input type="text" data-search-input placeholder="Filter by scheme name or benefit...">
        </div>
        <div class="filter-pills">
            <button type="button" class="filter-pill active" data-filter-value="ALL">All</button>
            <button type="button" class="filter-pill" data-filter-value="Submitted">Submitted</button>
            <button type="button" class="filter-pill" data-filter-value="Under Review">Under Review</button>
            <button type="button" class="filter-pill" data-filter-value="Approved">Approved</button>
            <button type="button" class="filter-pill" data-filter-value="Rejected">Rejected</button>
        </div>
    </div>

    <div class="table-wrap">
        <table class="saas-table">
            <thead>
                <tr>
                    <th>App ID</th>
                    <th>Scheme Name</th>
                    <th>Benefit</th>
                    <th>Applied At</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
                {{ rows_html | safe }}
            </tbody>
        </table>
    </div>
    <div class="empty-state" data-filter-empty style="display:none; margin-top:14px;">
        <h3>No matching applications</h3>
        <p>Try a different search keyword or status filter.</p>
    </div>
</div>
'''

STATUS_TEMPLATE = _build_shell(
    "Status Tracker",
    "Application Status Tracker",
    "Real-time tracking for submitted welfare scheme applications",
    "status",
    STATUS_BODY,
    '<a href="/citizen" class="btn btn-primary btn-sm">Check Eligibility</a>',
    include_chatbot=True
)


ADMIN_BODY = '''
<div class="card">
    <div class="card-header">
        <div>
            <span class="badge badge-emerald" style="margin-bottom:8px;">B2G SaaS Billing Overview</span>
            <h2 class="card-title">Subscription &amp; Transaction Revenue</h2>
            <p class="card-desc">
                Fixed ₹{{ "{:,.2f}".format(monthly_sub|default(10000.0)) }}/month + ₹{{ "%.0f"|format(per_tx_rate|default(5.0)) }} per application
                {% if latest_payment %}
                • Last Paid: <strong>₹{{ "{:,.2f}".format(latest_payment[2]) }}</strong> ({{ latest_payment[3] }})
                {% endif %}
            </p>
        </div>
        <div style="display:flex; gap:10px; flex-wrap:wrap;">
            <a href="/officer" class="btn btn-outline btn-sm">Open Officer Desk</a>
            <a href="/admin/billing" class="btn btn-primary btn-sm">Open GPay / QR Payment →</a>
        </div>
    </div>

    <div class="kpi-grid">
        <div class="kpi-card">
            <div class="kpi-top">
                <span class="kpi-label">Monthly Subscription</span>
                <span class="kpi-icon blue"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="1" y="4" width="22" height="16" rx="2"/><line x1="1" y1="10" x2="23" y2="10"/></svg></span>
            </div>
            <div class="kpi-value">₹{{ "{:,.2f}".format(monthly_sub|default(10000.0)) }}</div>
            <div class="kpi-meta">Fixed government platform fee</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-top">
                <span class="kpi-label">Applications Processed</span>
                <span class="kpi-icon indigo"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg></span>
            </div>
            <div class="kpi-value">{{ total_apps|default(0) }}</div>
            <div class="kpi-meta">Total database applications</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-top">
                <span class="kpi-label">Transaction Revenue</span>
                <span class="kpi-icon saffron"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg></span>
            </div>
            <div class="kpi-value">₹{{ "{:,.2f}".format(tx_revenue|default(0.0)) }}</div>
            <div class="kpi-meta">₹{{ "%.0f"|format(per_tx_rate|default(5.0)) }} × {{ total_apps|default(0) }} applications</div>
        </div>
        <div class="kpi-card highlight-emerald">
            <div class="kpi-top">
                <span class="kpi-label">Total Payable / Payout</span>
                <span class="kpi-icon emerald"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></span>
            </div>
            <div class="kpi-value">₹{{ "{:,.2f}".format(total_developer_earnings|default(10000.0)) }}</div>
            <div class="kpi-meta">Subscription + Transaction fees</div>
        </div>
    </div>
</div>

<div class="grid-2 section-gap">
    <div class="card">
        <div class="card-header">
            <div>
                <h2 class="card-title">Scheme Registry Analytics</h2>
                <p class="card-desc">Live distribution across State and Central governments</p>
            </div>
            <span class="badge badge-indigo">{{ schemes|length }} Schemes</span>
        </div>
        <div class="chart-box">
            <div class="donut-wrap">
                <svg viewBox="0 0 36 36" width="156" height="156" style="transform: rotate(-90deg);">
                    <circle cx="18" cy="18" r="15.915" fill="transparent" stroke="#e2e8f0" stroke-width="3.6"></circle>
                    <circle cx="18" cy="18" r="15.915" fill="transparent" stroke="#4f46e5" stroke-width="3.6"
                            stroke-dasharray="{{ admin_metrics.central_pct }} {{ 100 - admin_metrics.central_pct }}" stroke-dashoffset="0"></circle>
                    <circle cx="18" cy="18" r="15.915" fill="transparent" stroke="#ea580c" stroke-width="3.6"
                            stroke-dasharray="{{ admin_metrics.state_pct }} {{ 100 - admin_metrics.state_pct }}" stroke-dashoffset="-{{ admin_metrics.central_pct }}"></circle>
                </svg>
                <div class="donut-center">
                    <strong class="num-tabular">{{ schemes|length }}</strong>
                    <span>Active Schemes</span>
                </div>
            </div>
            <div class="chart-legend">
                <div class="legend-row">
                    <span class="legend-left"><span class="legend-dot" style="background:#4f46e5;"></span>Central Govt</span>
                    <span class="legend-val">{{ admin_metrics.central_schemes }} ({{ admin_metrics.central_pct }}%)</span>
                </div>
                <div class="legend-row">
                    <span class="legend-left"><span class="legend-dot" style="background:#ea580c;"></span>State Govt</span>
                    <span class="legend-val">{{ admin_metrics.state_schemes }} ({{ admin_metrics.state_pct }}%)</span>
                </div>
                <div class="legend-row">
                    <span class="legend-left"><span class="legend-dot" style="background:#059669;"></span>Registered Users</span>
                    <span class="legend-val">{{ admin_metrics.total_users }}</span>
                </div>
            </div>
        </div>
    </div>

    <div class="card">
        <div class="card-header">
            <div>
                <h2 class="card-title">Verification Pipeline Breakdown</h2>
                <p class="card-desc">Live application counts by officer decision state</p>
            </div>
            <a href="/officer" class="btn btn-outline btn-sm">Review Queue</a>
        </div>
        <div class="bar-list">
            {% for row in admin_metrics.status_bars %}
            <div>
                <div class="bar-item-head">
                    <span>{{ row.label }}</span>
                    <span class="num-tabular">{{ row.count }} ({{ row.pct }}%)</span>
                </div>
                <div class="bar-track">
                    <div class="bar-fill {{ row.color }}" style="width: {{ row.pct }}%;"></div>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</div>

<div class="card section-gap">
    <div class="card-header">
        <div>
            <h2 class="card-title">Add New Government Scheme</h2>
            <p class="card-desc">Publish a new Central or State scheme directly into the eligibility rule engine</p>
        </div>
        <span class="badge badge-saffron">Master Catalog Write</span>
    </div>

    <form action="/admin/add-scheme" method="POST">
        <div class="grid-2">
            <div class="form-group">
                <label>Scheme Name</label>
                <input type="text" name="name_en" required placeholder="e.g. Chief Minister Skill Fellowship">
            </div>
            <div class="form-group">
                <label>Category / Sector</label>
                <input type="text" name="category" value="General" placeholder="e.g. Education / Youth">
            </div>
        </div>
        <div class="grid-2">
            <div class="form-group">
                <label>Government Level</label>
                <select name="level">
                    <option value="State">State</option>
                    <option value="Central">Central</option>
                </select>
            </div>
            <div class="form-group">
                <label>Benefit Summary</label>
                <input type="text" name="benefit" required placeholder="e.g. ₹2,000 / Month Stipend">
            </div>
        </div>
        <div class="grid-2">
            <div class="form-group">
                <label>Max Annual Income (₹)</label>
                <input type="number" name="max_income" value="500000" placeholder="Max Income">
            </div>
            <div class="form-group">
                <label>Minimum Age</label>
                <input type="number" name="min_age" value="18" placeholder="Min Age">
            </div>
        </div>
        <div class="grid-2">
            <div class="form-group">
                <label>Official Portal URL</label>
                <input type="text" name="official_url" value="https://tn.gov.in/" placeholder="https://tn.gov.in/">
            </div>
            <div class="form-group">
                <label>Required Documents (comma separated)</label>
                <input type="text" name="documents" placeholder="e.g. Aadhaar Card, Income Certificate">
            </div>
        </div>
        <button type="submit" class="btn btn-primary">Add Scheme to Registry</button>
    </form>
</div>

<div class="card section-gap" data-filter-container>
    <div class="card-header">
        <div>
            <h2 class="card-title">Existing Master Schemes ({{ schemes|length }})</h2>
            <p class="card-desc">Search, filter by government level, or remove schemes from the database</p>
        </div>
    </div>

    <div class="table-toolbar">
        <div class="search-box">
            ''' + ICON_SEARCH + '''
            <input type="text" data-search-input placeholder="Search scheme ID, name, category, or benefit...">
        </div>
        <div class="filter-pills">
            <button type="button" class="filter-pill active" data-filter-value="ALL">All ({{ schemes|length }})</button>
            <button type="button" class="filter-pill" data-filter-value="State">State ({{ admin_metrics.state_schemes }})</button>
            <button type="button" class="filter-pill" data-filter-value="Central">Central ({{ admin_metrics.central_schemes }})</button>
        </div>
    </div>

    <div class="table-wrap">
        <table class="saas-table">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Scheme Name</th>
                    <th>Level</th>
                    <th>Category</th>
                    <th>Benefit</th>
                    <th>Action</th>
                </tr>
            </thead>
            <tbody>
                {% for s in schemes %}
                <tr data-filter-item data-item-filter="{{ s[3] }}" data-search-text="{{ s[0] }} {{ s[1] }} {{ s[2] }} {{ s[3] }} {{ s[5] }}">
                    <td class="mono num-tabular">#{{ s[0] }}</td>
                    <td><strong>{{ s[1] }}</strong></td>
                    <td><span class="badge {% if s[3] == 'State' %}badge-saffron{% else %}badge-indigo{% endif %}">{{ s[3] }}</span></td>
                    <td><span class="badge badge-slate">{{ s[2] }}</span></td>
                    <td>{{ s[5] }}</td>
                    <td>
                        <form action="/admin/delete-scheme/{{ s[0] }}" method="POST" style="display:inline;" onsubmit="return confirm('Delete scheme #{{ s[0] }} ({{ s[1] }})?');">
                            <button type="submit" class="btn btn-ghost-danger">Delete</button>
                        </form>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    <div class="empty-state" data-filter-empty style="display:none; margin-top:14px;">
        <h3>No matching schemes</h3>
        <p>Adjust your search term or level filter.</p>
    </div>
</div>
'''

ADMIN_TEMPLATE = _build_shell(
    "Admin Portal",
    "Super Admin Console",
    "Master scheme registry, verification analytics, and B2G SaaS overview",
    "admin",
    ADMIN_BODY,
    '<a href="/officer" class="btn btn-outline btn-sm">Officer Desk</a><a href="/admin/billing" class="btn btn-primary btn-sm">Billing &amp; UPI</a>'
)


OFFICER_BODY = '''
<div class="kpi-grid">
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Total Queue</span>
            <span class="kpi-icon blue"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><rect x="8" y="2" width="8" height="4" rx="1"/></svg></span>
        </div>
        <div class="kpi-value">{{ officer_metrics.total|default(apps|length) }}</div>
        <div class="kpi-meta">Total applications received</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Submitted</span>
            <span class="kpi-icon indigo"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 16 12 14 15 10 15 8 12 2 12"/></svg></span>
        </div>
        <div class="kpi-value">{{ officer_metrics.submitted|default(0) }}</div>
        <div class="kpi-meta">New unreviewed submissions</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Under Review</span>
            <span class="kpi-icon amber"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg></span>
        </div>
        <div class="kpi-value">{{ officer_metrics.under_review|default(0) }}</div>
        <div class="kpi-meta">Active verification in progress</div>
    </div>
    <div class="kpi-card highlight-emerald">
        <div class="kpi-top">
            <span class="kpi-label">Approved</span>
            <span class="kpi-icon emerald"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></span>
        </div>
        <div class="kpi-value">{{ officer_metrics.approved|default(0) }}</div>
        <div class="kpi-meta">{{ officer_metrics.rejected|default(0) }} rejected</div>
    </div>
</div>

<div class="card section-gap">
    <div class="card-header" style="margin-bottom:12px;">
        <div>
            <h2 class="card-title">Queue Status Distribution</h2>
            <p class="card-desc">Live breakdown across Submitted, Under Review, Approved, and Rejected applications</p>
        </div>
        <span class="badge badge-blue">Real-Time Queue</span>
    </div>
    <div class="bar-list">
        {% for row in officer_metrics.status_bars %}
        <div>
            <div class="bar-item-head">
                <span>{{ row.label }}</span>
                <span class="num-tabular">{{ row.count }} ({{ row.pct }}%)</span>
            </div>
            <div class="bar-track">
                <div class="bar-fill {{ row.color }}" style="width: {{ row.pct }}%;"></div>
            </div>
        </div>
        {% endfor %}
    </div>
</div>

<div class="card section-gap" data-filter-container>
    <div class="card-header">
        <div>
            <h2 class="card-title">Officer Verification Desk</h2>
            <p class="card-desc">Inspect citizen applications and update official verification statuses in real time</p>
        </div>
        <a href="/admin" class="btn btn-outline btn-sm">Admin Console</a>
    </div>

    <div class="table-toolbar">
        <div class="search-box">
            ''' + ICON_SEARCH + '''
            <input type="text" data-search-input placeholder="Search app ID, citizen name, or scheme...">
        </div>
        <div class="filter-pills">
            <button type="button" class="filter-pill active" data-filter-value="ALL">All</button>
            <button type="button" class="filter-pill" data-filter-value="Submitted">Submitted</button>
            <button type="button" class="filter-pill" data-filter-value="Under Review">Under Review</button>
            <button type="button" class="filter-pill" data-filter-value="Approved">Approved</button>
            <button type="button" class="filter-pill" data-filter-value="Rejected">Rejected</button>
        </div>
    </div>

    <div class="table-wrap">
        <table class="saas-table">
            <thead>
                <tr>
                    <th>App ID</th>
                    <th>Citizen</th>
                    <th>Scheme</th>
                    <th>Applied At</th>
                    <th>Current Status</th>
                    <th>Update Status</th>
                </tr>
            </thead>
            <tbody>
                {{ rows_html | safe }}
            </tbody>
        </table>
    </div>
    <div class="empty-state" data-filter-empty style="display:none; margin-top:14px;">
        <h3>No matching applications</h3>
        <p>Try adjusting your search query or status filter.</p>
    </div>
</div>
'''

OFFICER_TEMPLATE = _build_shell(
    "Officer Portal",
    "Officer Verification Desk",
    "Citizen application review queue and status adjudication",
    "officer",
    OFFICER_BODY,
    '<a href="/admin" class="btn btn-outline btn-sm">Admin Portal</a>'
)


BILLING_BODY = '''
<div class="kpi-grid-3">
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Monthly Subscription</span>
            <span class="kpi-icon blue"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="1" y="4" width="22" height="16" rx="2"/><line x1="1" y1="10" x2="23" y2="10"/></svg></span>
        </div>
        <div class="kpi-value">₹{{ "{:,.2f}".format(monthly_sub) }}</div>
        <div class="kpi-meta">Fixed monthly B2G SaaS license</div>
    </div>
    <div class="kpi-card">
        <div class="kpi-top">
            <span class="kpi-label">Transaction Usage ({{ total_apps }} × ₹{{ "%.0f"|format(per_tx_rate) }})</span>
            <span class="kpi-icon indigo"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg></span>
        </div>
        <div class="kpi-value">₹{{ "{:,.2f}".format(tx_revenue) }}</div>
        <div class="kpi-meta">Metered per citizen application</div>
    </div>
    <div class="kpi-card highlight-emerald">
        <div class="kpi-top">
            <span class="kpi-label">Total Payable Now</span>
            <span class="kpi-icon emerald"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg></span>
        </div>
        <div class="kpi-value">₹{{ "{:,.2f}".format(total_developer_earnings) }}</div>
        <div class="kpi-meta">Ready for UPI / PFMS settlement</div>
    </div>
</div>

<div class="card section-gap">
    <div class="card-header" style="margin-bottom:12px;">
        <div>
            <h2 class="card-title">Invoice Composition</h2>
            <p class="card-desc">Live ratio between fixed SaaS platform subscription ({{ sub_pct }}%) and metered application fees ({{ tx_pct }}%)</p>
        </div>
        <span class="badge badge-emerald">Current Cycle</span>
    </div>
    <div style="height:12px; border-radius:999px; overflow:hidden; display:flex; background:#e2e8f0;">
        <div style="width:{{ sub_pct }}%; background:#2563eb;" title="Subscription: ₹{{ '{:,.2f}'.format(monthly_sub) }}"></div>
        <div style="width:{{ tx_pct }}%; background:#059669;" title="Usage: ₹{{ '{:,.2f}'.format(tx_revenue) }}"></div>
    </div>
    <div style="display:flex; justify-content:space-between; font-size:0.78rem; color:var(--text-secondary); margin-top:8px; flex-wrap:wrap; gap:8px;">
        <span><strong style="color:#2563eb;">■</strong> Subscription: ₹{{ "{:,.2f}".format(monthly_sub) }}</span>
        <span><strong style="color:#059669;">■</strong> Usage Fees: ₹{{ "{:,.2f}".format(tx_revenue) }}</span>
    </div>
</div>

<div class="grid-asymmetric section-gap">
    <div class="card qr-card">
        <span class="badge badge-blue" style="margin-bottom:8px;">Instant UPI Settlement</span>
        <h3 class="card-title">Scan &amp; Pay via GPay / UPI</h3>
        <p class="card-desc">{{ payee_name }}</p>

        <div class="qr-frame">
            <img src="{{ qr_url }}" alt="UPI QR Code">
        </div>

        <div class="upi-pill">
            <span class="mono">{{ upi_id }}</span>
            <button type="button" class="copy-btn" data-copy-text="{{ upi_id }}">Copy</button>
        </div>

        <div style="font-size:1.05rem; font-weight:800; color:#047857; margin:6px 0 14px;" class="num-tabular">
            Amount: ₹{{ "{:,.2f}".format(total_developer_earnings) }}
        </div>

        <a href="{{ upi_uri }}" class="btn btn-primary btn-block">Pay via GPay / UPI App</a>
    </div>

    <div class="card">
        <div class="card-header">
            <div>
                <h3 class="card-title">Record Subscription Settlement</h3>
                <p class="card-desc">Log verified UPI or PFMS treasury settlement to the ledger</p>
            </div>
        </div>

        <form action="/admin/pay-subscription" method="POST">
            <div class="form-group">
                <label>Payment App / Channel</label>
                <select name="payment_method">
                    <option value="Google Pay (GPay UPI)">Google Pay (GPay UPI)</option>
                    <option value="UPI QR Scan">UPI QR Scan</option>
                    <option value="PFMS / Treasury Transfer">PFMS / Treasury Transfer</option>
                </select>
            </div>
            <div class="form-group">
                <label>UPI / Transaction Ref ID (Optional)</label>
                <input type="text" name="upi_ref_id" placeholder="e.g. GPAY123456789">
            </div>
            <button type="submit" class="btn btn-emerald btn-block">
                Confirm &amp; Record Payment (₹{{ "{:,.2f}".format(total_developer_earnings) }})
            </button>
        </form>

        <hr style="border:none; border-top:1px solid var(--border-color); margin:22px 0;">

        <h3 class="card-title" style="margin-bottom:12px;">Plan &amp; Payee Settings</h3>
        <form action="/admin/update-subscription" method="POST">
            <div class="grid-2">
                <div class="form-group">
                    <label>Monthly Subscription Fee (₹)</label>
                    <input type="number" step="0.01" name="monthly_subscription_fee" value="{{ monthly_sub }}">
                </div>
                <div class="form-group">
                    <label>Developer UPI ID</label>
                    <input type="text" name="developer_upi_id" value="{{ upi_id }}">
                </div>
            </div>
            <button type="submit" class="btn btn-dark">Update Plan Settings</button>
        </form>
    </div>
</div>

<div class="card section-gap">
    <div class="card-header">
        <div>
            <h2 class="card-title">Settlement Payment History</h2>
            <p class="card-desc">Recorded B2G subscription and transaction fee payments</p>
        </div>
        <span class="badge badge-slate">{{ payments|length }} Records</span>
    </div>
    <div class="table-wrap">
        <table class="saas-table">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Billing Cycle</th>
                    <th>Amount</th>
                    <th>Method</th>
                    <th>Reference ID</th>
                    <th>Status</th>
                    <th>Paid At</th>
                </tr>
            </thead>
            <tbody>
                {% if payments %}
                    {% for p in payments %}
                    <tr>
                        <td class="mono num-tabular">#{{ p[0] }}</td>
                        <td>{{ p[1] }}</td>
                        <td class="num-tabular"><strong>₹{{ "{:,.2f}".format(p[2]) }}</strong></td>
                        <td>{{ p[3] }}</td>
                        <td><code>{{ p[4] }}</code></td>
                        <td><span class="badge badge-emerald">{{ p[5] }}</span></td>
                        <td class="mono" style="font-size:0.8rem;">{{ p[6] }}</td>
                    </tr>
                    {% endfor %}
                {% else %}
                    <tr>
                        <td colspan="7" style="text-align:center; color:#64748b; padding:28px;">No subscription payments recorded yet.</td>
                    </tr>
                {% endif %}
            </tbody>
        </table>
    </div>
</div>
'''

BILLING_TEMPLATE = _build_shell(
    "B2G Billing &amp; UPI",
    "B2G SaaS Billing &amp; Settlement",
    "Monthly subscription fees, per-application metering, and UPI settlement ledger",
    "billing",
    BILLING_BODY,
    '<a href="/admin" class="btn btn-outline btn-sm">← Admin Console</a>'
)
