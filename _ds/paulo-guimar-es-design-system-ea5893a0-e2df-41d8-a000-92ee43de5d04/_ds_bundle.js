/* @ds-bundle: {"format":3,"namespace":"PauloGuimarEsDesignSystem_ea5893","components":[],"sourceHashes":{"ui_kits/nutribuddy/AppHeader.jsx":"6062955b2950","ui_kits/nutribuddy/AppSidebar.jsx":"3987860b5708","ui_kits/nutribuddy/MetricCard.jsx":"e413b2776089","ui_kits/system_design/CodeDisplay.jsx":"b019d3d60510","ui_kits/system_design/EffectHeader.jsx":"0f01fcbb090a","ui_kits/system_design/PreviewFrame.jsx":"141169a439dc","ui_kits/system_design/Sidebar.jsx":"397ba7a632c0","ui_kits/system_design/data.jsx":"6f7849078d56"},"inlinedExternals":[],"unexposedExports":[]} */

(() => {

const __ds_ns = (window.PauloGuimarEsDesignSystem_ea5893 = window.PauloGuimarEsDesignSystem_ea5893 || {});

const __ds_scope = {};

(__ds_ns.__errors = __ds_ns.__errors || []);

// ui_kits/nutribuddy/AppHeader.jsx
try { (() => {
function AppHeader({
  title,
  eyebrow
}) {
  return /*#__PURE__*/React.createElement("header", {
    className: "nb-header"
  }, /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("div", {
    className: "nb-eye"
  }, eyebrow), /*#__PURE__*/React.createElement("h1", {
    className: "nb-title"
  }, title)), /*#__PURE__*/React.createElement("div", {
    className: "nb-head-actions"
  }, /*#__PURE__*/React.createElement("input", {
    className: "nb-search",
    placeholder: "Buscar alimento, refei\xE7\xE3o..."
  }), /*#__PURE__*/React.createElement("button", {
    className: "nb-btn nb-btn-primary"
  }, "+ Registrar refei\xE7\xE3o")));
}
window.AppHeader = AppHeader;
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/nutribuddy/AppHeader.jsx", error: String((e && e.message) || e) }); }

// ui_kits/nutribuddy/AppSidebar.jsx
try { (() => {
function AppSidebar({
  active,
  onSelect
}) {
  const items = [{
    id: 'dashboard',
    label: 'Dashboard',
    icon: 'M3 13h8V3H3v10zm0 8h8v-6H3v6zm10 0h8V11h-8v10zm0-18v6h8V3h-8z'
  }, {
    id: 'dna',
    label: 'Meu DNA',
    icon: 'M4 4c4 0 4 16 8 16S16 4 20 4M4 20c4 0 4-16 8-16s4 16 8 16'
  }, {
    id: 'meals',
    label: 'Refeições',
    icon: 'M3 3h18v18H3zM3 9h18M9 3v18'
  }, {
    id: 'progress',
    label: 'Progresso',
    icon: 'M4 20V10m6 10V4m6 16v-8'
  }, {
    id: 'settings',
    label: 'Ajustes',
    icon: 'M12 15a3 3 0 100-6 3 3 0 000 6zM19 12a7 7 0 01-.18 1.6l2.12 1.65-2 3.46-2.5-1a7 7 0 01-2.77 1.6L13.2 22h-4l-.47-2.69a7 7 0 01-2.77-1.6l-2.5 1-2-3.46 2.12-1.65A7 7 0 015 12c0-.55.06-1.09.18-1.6L3.06 8.75l2-3.46 2.5 1a7 7 0 012.77-1.6L10.8 2h4l.47 2.69a7 7 0 012.77 1.6l2.5-1 2 3.46-2.12 1.65c.12.51.18 1.05.18 1.6z'
  }];
  return /*#__PURE__*/React.createElement("aside", {
    className: "nb-aside"
  }, /*#__PURE__*/React.createElement("div", {
    className: "nb-brand"
  }, /*#__PURE__*/React.createElement("div", {
    className: "nb-logo-tile"
  }, /*#__PURE__*/React.createElement("img", {
    src: "../../assets/logos/nutribuddy-icon-white.svg",
    alt: ""
  })), /*#__PURE__*/React.createElement("span", null, "NutriBuddy")), /*#__PURE__*/React.createElement("nav", {
    className: "nb-nav"
  }, items.map(i => /*#__PURE__*/React.createElement("button", {
    key: i.id,
    className: `nb-nav-item ${active === i.id ? 'is-active' : ''}`,
    onClick: () => onSelect(i.id)
  }, /*#__PURE__*/React.createElement("svg", {
    width: "18",
    height: "18",
    viewBox: "0 0 24 24",
    fill: "none",
    stroke: "currentColor",
    strokeWidth: "1.75",
    strokeLinecap: "round",
    strokeLinejoin: "round"
  }, /*#__PURE__*/React.createElement("path", {
    d: i.icon
  })), /*#__PURE__*/React.createElement("span", null, i.label)))), /*#__PURE__*/React.createElement("div", {
    className: "nb-aside-foot"
  }, /*#__PURE__*/React.createElement("div", {
    className: "nb-avatar"
  }, "P"), /*#__PURE__*/React.createElement("div", {
    className: "nb-me"
  }, /*#__PURE__*/React.createElement("div", {
    className: "nb-me-name"
  }, "Paulo G."), /*#__PURE__*/React.createElement("div", {
    className: "nb-me-plan"
  }, "Plano gen\xE9tico \xB7 Pro"))));
}
window.AppSidebar = AppSidebar;
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/nutribuddy/AppSidebar.jsx", error: String((e && e.message) || e) }); }

// ui_kits/nutribuddy/MetricCard.jsx
try { (() => {
function MetricCard({
  eyebrow,
  value,
  unit,
  delta,
  accent
}) {
  const pos = (delta || '').startsWith('+');
  return /*#__PURE__*/React.createElement("div", {
    className: "nb-metric",
    style: {
      borderTopColor: accent || 'transparent',
      borderTopWidth: accent ? '3px' : '1px',
      borderTopStyle: 'solid'
    }
  }, /*#__PURE__*/React.createElement("div", {
    className: "nb-metric-eye"
  }, eyebrow), /*#__PURE__*/React.createElement("div", {
    className: "nb-metric-row"
  }, /*#__PURE__*/React.createElement("span", {
    className: "nb-metric-val"
  }, value), /*#__PURE__*/React.createElement("span", {
    className: "nb-metric-unit"
  }, unit)), delta && /*#__PURE__*/React.createElement("div", {
    className: `nb-metric-delta ${pos ? 'pos' : 'neg'}`
  }, delta));
}
window.MetricCard = MetricCard;
function DnaStage() {
  return /*#__PURE__*/React.createElement("div", {
    className: "nb-dna-stage"
  }, /*#__PURE__*/React.createElement("div", {
    className: "nb-dna-text"
  }, /*#__PURE__*/React.createElement("div", {
    className: "nb-eye",
    style: {
      color: 'var(--fg-muted)'
    }
  }, "Seu perfil gen\xE9tico"), /*#__PURE__*/React.createElement("h2", {
    className: "nb-dna-h"
  }, "Metabolismo de lip\xEDdios", /*#__PURE__*/React.createElement("br", null), /*#__PURE__*/React.createElement("em", null, "acelerado"), "."), /*#__PURE__*/React.createElement("p", {
    className: "nb-dna-p"
  }, "Com base nos marcadores ", /*#__PURE__*/React.createElement("code", null, "FTO"), ", ", /*#__PURE__*/React.createElement("code", null, "APOE"), " e ", /*#__PURE__*/React.createElement("code", null, "PPARG"), ", priorizamos gorduras mono-insaturadas e reduzimos carboidratos simples no seu plano."), /*#__PURE__*/React.createElement("div", {
    className: "nb-dna-actions"
  }, /*#__PURE__*/React.createElement("button", {
    className: "nb-btn nb-btn-primary"
  }, "Ver plano completo"), /*#__PURE__*/React.createElement("button", {
    className: "nb-btn nb-btn-ghost"
  }, "Baixar relat\xF3rio"))), /*#__PURE__*/React.createElement("div", {
    className: "nb-dna-visual"
  }, /*#__PURE__*/React.createElement("img", {
    src: "../../assets/logos/nutribuddy-icon.svg",
    alt: "DNA"
  })));
}
window.DnaStage = DnaStage;
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/nutribuddy/MetricCard.jsx", error: String((e && e.message) || e) }); }

// ui_kits/system_design/CodeDisplay.jsx
try { (() => {
function CodeDisplay({
  effect
}) {
  const code = `// ${effect.name}
// ${effect.category}
import { motion } from 'framer-motion';

export default function ${effect.id.replace(/-/g, '_')}() {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, ease: [0.4, 0, 0.2, 1] }}
      className="editorial-card"
    >
      {/* ${effect.desc} */}
    </motion.div>
  );
}`;
  const [copied, setCopied] = React.useState(false);
  const onCopy = () => {
    setCopied(true);
    setTimeout(() => setCopied(false), 1400);
  };
  const lines = code.split('\n');
  return /*#__PURE__*/React.createElement("div", {
    className: "pg-code"
  }, /*#__PURE__*/React.createElement("div", {
    className: "pg-code-head"
  }, /*#__PURE__*/React.createElement("span", {
    className: "pg-code-title"
  }, effect.id, ".tsx"), /*#__PURE__*/React.createElement("button", {
    className: "pg-code-copy",
    onClick: onCopy
  }, copied ? 'Copiado' : 'Copiar')), /*#__PURE__*/React.createElement("div", {
    className: "pg-code-body code-scrollbar"
  }, lines.map((l, i) => /*#__PURE__*/React.createElement("div", {
    key: i,
    className: "pg-code-line"
  }, /*#__PURE__*/React.createElement("span", {
    className: "pg-code-ln"
  }, String(i + 1).padStart(2, '0')), /*#__PURE__*/React.createElement("span", {
    className: "pg-code-src"
  }, l || ' ')))));
}
window.CodeDisplay = CodeDisplay;
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/system_design/CodeDisplay.jsx", error: String((e && e.message) || e) }); }

// ui_kits/system_design/EffectHeader.jsx
try { (() => {
function EffectHeader({
  effect,
  index
}) {
  return /*#__PURE__*/React.createElement("header", {
    className: "pg-header"
  }, /*#__PURE__*/React.createElement("div", null, /*#__PURE__*/React.createElement("span", {
    className: "pg-header-n"
  }, String(index).padStart(2, '0')), /*#__PURE__*/React.createElement("h2", {
    className: "pg-header-title"
  }, effect.name)), /*#__PURE__*/React.createElement("span", {
    className: "pg-header-cat"
  }, effect.category));
}
window.EffectHeader = EffectHeader;
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/system_design/EffectHeader.jsx", error: String((e && e.message) || e) }); }

// ui_kits/system_design/PreviewFrame.jsx
try { (() => {
function PreviewFrame({
  effect
}) {
  const content = (() => {
    switch (effect.id) {
      case 'layout':
        return /*#__PURE__*/React.createElement("div", {
          className: "pv-layout"
        }, /*#__PURE__*/React.createElement("div", {
          className: "pv-layout-aside"
        }), /*#__PURE__*/React.createElement("div", {
          className: "pv-layout-main"
        }, /*#__PURE__*/React.createElement("div", {
          className: "pv-layout-h1"
        }), /*#__PURE__*/React.createElement("div", {
          className: "pv-layout-card"
        }), /*#__PURE__*/React.createElement("div", {
          className: "pv-layout-code"
        })));
      case 'code':
        return /*#__PURE__*/React.createElement("div", {
          className: "pv-code"
        }, /*#__PURE__*/React.createElement("div", {
          className: "pv-code-head"
        }, /*#__PURE__*/React.createElement("span", {
          className: "pv-dot",
          style: {
            background: '#ff5f56'
          }
        }), /*#__PURE__*/React.createElement("span", {
          className: "pv-dot",
          style: {
            background: '#ffbd2e'
          }
        }), /*#__PURE__*/React.createElement("span", {
          className: "pv-dot",
          style: {
            background: '#27c93f'
          }
        }), /*#__PURE__*/React.createElement("span", {
          className: "pv-code-title"
        }, "layout.tsx")), /*#__PURE__*/React.createElement("pre", null, `01  export default function Layout() {
02    return (
03      <main className="editorial">
04        <Sidebar />
05        <Preview />
06      </main>
07    );
08  }`));
      case 'liquid':
        return /*#__PURE__*/React.createElement("div", {
          className: "pv-liquid"
        });
      case 'scramble':
      case 'scramble-link':
        return /*#__PURE__*/React.createElement("div", {
          className: "pv-scramble"
        }, /*#__PURE__*/React.createElement("span", {
          "data-scramble": true
        }, "ANAMNESE"));
      case 'reveal-text':
      case 'reveal-letter':
        return /*#__PURE__*/React.createElement("div", {
          className: "pv-reveal"
        }, /*#__PURE__*/React.createElement("span", null, "Revela\xE7\xE3o"));
      case 'globals':
        return /*#__PURE__*/React.createElement("div", {
          className: "pv-globals"
        }, /*#__PURE__*/React.createElement("div", {
          className: "pv-swatch",
          style: {
            background: 'var(--bg)'
          }
        }), /*#__PURE__*/React.createElement("div", {
          className: "pv-swatch",
          style: {
            background: 'var(--bg-cream)'
          }
        }), /*#__PURE__*/React.createElement("div", {
          className: "pv-swatch",
          style: {
            background: 'var(--bg-ink)'
          }
        }), /*#__PURE__*/React.createElement("div", {
          className: "pv-swatch",
          style: {
            background: 'var(--primary)'
          }
        }));
      default:
        return /*#__PURE__*/React.createElement("div", {
          className: "pv-generic"
        }, /*#__PURE__*/React.createElement("div", {
          className: "pv-orb"
        }));
    }
  })();
  return /*#__PURE__*/React.createElement("div", {
    className: "pg-preview",
    key: effect.id
  }, content);
}
window.PreviewFrame = PreviewFrame;
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/system_design/PreviewFrame.jsx", error: String((e && e.message) || e) }); }

// ui_kits/system_design/Sidebar.jsx
try { (() => {
function Sidebar({
  effects,
  categories,
  selectedId,
  onSelect
}) {
  return /*#__PURE__*/React.createElement("aside", {
    className: "pg-aside"
  }, /*#__PURE__*/React.createElement("div", {
    className: "pg-aside-head"
  }, /*#__PURE__*/React.createElement("h1", {
    className: "pg-brand"
  }, "Paulo Guimar\xE3es"), /*#__PURE__*/React.createElement("p", {
    className: "pg-brand-sub"
  }, "System design")), /*#__PURE__*/React.createElement("nav", {
    className: "pg-nav"
  }, categories.map(cat => /*#__PURE__*/React.createElement("div", {
    key: cat,
    className: "pg-group"
  }, /*#__PURE__*/React.createElement("div", {
    className: "pg-group-label"
  }, cat), /*#__PURE__*/React.createElement("ul", null, effects.filter(e => e.category === cat).map(e => {
    const idx = effects.findIndex(x => x.id === e.id) + 1;
    const sel = e.id === selectedId;
    return /*#__PURE__*/React.createElement("li", {
      key: e.id
    }, /*#__PURE__*/React.createElement("button", {
      className: `pg-item ${sel ? 'is-selected' : ''}`,
      onClick: () => onSelect(e.id)
    }, /*#__PURE__*/React.createElement("span", {
      className: "pg-item-n"
    }, String(idx).padStart(2, '0')), /*#__PURE__*/React.createElement("span", {
      className: "pg-item-name"
    }, e.name)));
  }))))), /*#__PURE__*/React.createElement("div", {
    className: "pg-aside-foot"
  }, /*#__PURE__*/React.createElement("p", null, effects.length, " efeitos dispon\xEDveis")));
}
window.Sidebar = Sidebar;
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/system_design/Sidebar.jsx", error: String((e && e.message) || e) }); }

// ui_kits/system_design/data.jsx
try { (() => {
// Fake data for the showcase — shape matches data/effects.ts
window.EFFECTS = [{
  id: 'layout',
  category: 'Sistema',
  name: 'Layout Principal',
  desc: 'Estrutura sidebar + preview + código, a composição canônica.'
}, {
  id: 'code',
  category: 'Sistema',
  name: 'Code Display',
  desc: 'Exibição de código com line numbers, highlight e copy-to-clipboard.'
}, {
  id: 'globals',
  category: 'Sistema',
  name: 'Estilos Globais',
  desc: 'Fontes, cores e scrollbars — a base tipográfica do diretório.'
}, {
  id: 'liquid',
  category: 'WebGL Shaders',
  name: 'Distorção Líquida',
  desc: 'Shader metaball com pull, stretch e melt. Fragmento único, três variantes.'
}, {
  id: 'distorted',
  category: 'React Three Fiber',
  name: 'Texto Distorcido WebGL',
  desc: 'Componente R3F com shader customizado de distorção em tempo real.'
}, {
  id: 'scene',
  category: 'React Three Fiber',
  name: 'Cena 3D Principal',
  desc: 'Cena com múltiplos textos serif, luz direcional, sombras suaves.'
}, {
  id: 'scramble',
  category: 'React Hooks',
  name: 'Text Scramble',
  desc: 'Hook de embaralhamento de caracteres, animação controlada por progress.'
}, {
  id: 'scramble-link',
  category: 'React Components',
  name: 'Scramble Link',
  desc: 'Link anchor com scramble no hover — variante mono, monospace-aware.'
}, {
  id: 'scroll',
  category: 'Framer Motion',
  name: 'Scroll To Explore',
  desc: 'Fade-in + scramble ao atingir viewport. Intersection observer + useSpring.'
}, {
  id: 'main',
  category: 'Page Layout',
  name: 'Página Principal',
  desc: 'Composição completa — hero, grid de efeitos e footer editorial.'
}, {
  id: 'reveal-letter',
  category: 'CSS Effects',
  name: 'Reveal Letter',
  desc: 'Letra com clip-path dinâmico, sem JS. Animação CSS puro.'
}, {
  id: 'reveal-text',
  category: 'CSS Effects',
  name: 'Reveal Text',
  desc: 'Texto com revelação progressiva por mask-image e transform.'
}];
window.CATEGORIES = ['Sistema', 'WebGL Shaders', 'React Three Fiber', 'React Hooks', 'React Components', 'Framer Motion', 'Page Layout', 'CSS Effects'];
})(); } catch (e) { __ds_ns.__errors.push({ path: "ui_kits/system_design/data.jsx", error: String((e && e.message) || e) }); }

})();
