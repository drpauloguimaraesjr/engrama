# Ligar o Firebase ao Cérebro

O que o Firebase resolve aqui: **as suas respostas, o que você acerta e erra, e
o que precisa rever — sincronizado entre computador, celular e Mac.**

O arquivo `cerebro-db.js` já está pronto. Falta só a configuração.

---

## Passo 1 — pegar a config do projeto

1. Abra o [Firebase Console](https://console.firebase.google.com) e escolha seu projeto
2. ⚙️ **Configurações do projeto** → aba **Geral** → role até **Seus apps**
3. Se não houver app Web, clique em **`</>`** e registre um (nome: `Cérebro`)
4. Copie o objeto `firebaseConfig`

Cole no topo do `cerebro-db.js`, substituindo:

```js
var FIREBASE = {
  apiKey: "AIza...",
  authDomain: "seu-projeto.firebaseapp.com",
  projectId: "seu-projeto",
  storageBucket: "seu-projeto.appspot.com",
  messagingSenderId: "000000000000",
  appId: "1:000000000000:web:abc123"
};
```

> Essas chaves **podem** ficar no repositório — no Firebase Web elas são
> públicas por design. Quem protege os dados são as **regras** do passo 3.

## Passo 2 — ativar os serviços

No console do Firebase:

- **Authentication** → Sign-in method → ative **Google**
- **Firestore Database** → Criar banco de dados → modo **produção**

## Passo 3 — regras de segurança (importante)

Firestore → aba **Regras** → cole e publique:

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {

    // Cada pessoa só enxerga o próprio cérebro.
    match /usuarios/{uid}/{documento=**} {
      allow read, write: if request.auth != null && request.auth.uid == uid;
    }

    // Cadastros de acesso: qualquer um cria, só o dono lê.
    match /acessos/{doc} {
      allow create: if true;
      allow read, update, delete: if request.auth != null
        && request.auth.token.email == 'drpauloguimaraesjr@gmail.com';
    }
  }
}
```

Troque o e-mail se quiser outro dono.

## Passo 4 — usar

Inclua nas páginas (já vai entrar automaticamente quando a gente conectar):

```html
<script src="/cerebro-db.js" defer></script>
```

E no código:

```js
cerebroDB.entrar();                          // login com Google

cerebroDB.responder('2024#12', true, {tema:'Ortopedia'});
cerebroDB.consultar('2024#12');              // → o registro, ou null
cerebroDB.esquecer('2024#12');               // o "olhinho refazer"

cerebroDB.paraRevisarHoje();                 // ⭐ o que revisar HOJE
cerebroDB.estatisticas();                    // onde você erra mais
cerebroDB.estado();                          // pendentes, autenticado…
```

---

## O que ele faz sozinho

**Repetição espaçada.** Cada questão respondida ganha uma data de revisão:

| Acertos seguidos | Volta em |
|---|---|
| 1º | 1 dia |
| 2º | 3 dias |
| 3º | 7 dias |
| 4º | 16 dias |
| 5º | 35 dias |
| 6º | 90 dias |
| 7º | 180 dias |

**Errou → volta para 1 dia.** É isso que transforma "site de questões" em
cérebro: ele passa a te dizer *o que estudar hoje*, em vez de você adivinhar.

**Funciona offline.** Grava local primeiro, sincroniza quando houver rede e
login. Você pode estudar no avião e o progresso sobe depois.
