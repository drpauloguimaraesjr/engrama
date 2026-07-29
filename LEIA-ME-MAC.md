# Acervo Medicina do Esporte — rodar no Mac

Servidor local, **offline**, sem publicar nada na internet.

---

## 1. Levar a pasta para o Mac

Escolha um jeito:

- **iCloud Drive / Dropbox / Google Drive** — jogue a pasta lá e espere sincronizar (mais simples)
- **Pendrive** — copie a pasta inteira
- **AirDrop** — compacte antes (`.zip`) porque são muitos arquivos
- **Git privado** — se quiser versionar (aí o `npx` fica ainda mais direto, veja o item 4)

> A pasta tem ~200 arquivos entre HTML e PDF. Copie **inteira**, sem deixar nada para trás — as páginas se referenciam entre si.

## 2. Instalar o Node (uma vez só)

O Mac não vem com Node. Instale de um destes jeitos:

**Opção A — site oficial (mais fácil)**
Baixe o instalador LTS em <https://nodejs.org> e siga o assistente.

**Opção B — Homebrew**
```bash
brew install node
```

Confira se deu certo:
```bash
node --version
```
Precisa aparecer `v16` ou maior.

## 3. Rodar o acervo

Abra o **Terminal**, entre na pasta e rode:

```bash
cd ~/Documents/medicina-do-esporte
npx .
```

Pronto — o navegador abre sozinho no **Cérebro de Estudo**.

> Dica: no Terminal, você pode digitar `cd ` (com espaço) e **arrastar a pasta** pra dentro da janela — ele preenche o caminho.

### Variações

```bash
npx . --porta 8080      # escolher a porta
npx . --sem-abrir       # não abrir o navegador sozinho
npm start               # mesma coisa que npx .
```

Se a porta estiver ocupada, ele tenta a seguinte automaticamente.
Para parar: **Ctrl+C**.

## 4. Instalar como comando global (opcional)

Assim você roda de qualquer lugar, só digitando `acervo`:

```bash
cd ~/Documents/medicina-do-esporte
npm link
```

Depois, de qualquer pasta:
```bash
acervo
```

Para desinstalar: `npm unlink -g acervo-medicina-do-esporte`

## 5. Atalho no Dock (opcional)

Para não precisar do Terminal:

1. Abra o **Automator** → novo **Aplicativo**
2. Adicione a ação **Executar Shell Script**
3. Cole (ajuste o caminho):
   ```bash
   cd ~/Documents/medicina-do-esporte && /usr/local/bin/npx .
   ```
4. Salve como **Acervo.app** e arraste para o Dock

---

## Perguntas rápidas

**Precisa de internet?**
Não. Só as fontes bonitas vêm da web — sem internet o site funciona igual, com a fonte do sistema.

**Isso publica meu material em algum lugar?**
Não. O `package.json` está marcado como `"private": true` e o servidor só escuta em `localhost` — ninguém na rede acessa.

**E o site na Vercel?**
Continua funcionando normalmente. Este servidor local é uma **cópia offline** — bom para estudar em avião, consultório sem sinal, ou quando quiser garantir acesso.

**O Palácio e as anotações funcionam offline?**
As anotações e o Pomodoro sim (ficam no navegador). A sincronização em nuvem do Palácio precisa de internet — offline ele guarda local e sincroniza quando você voltar ao site publicado.
