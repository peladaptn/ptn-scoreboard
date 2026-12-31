# Configurar o Firebase

**Já está feito** no projeto `ptn-scoreboard`, desde 31/12/2026. Este guia serve para refazer do zero ou incluir operadores (passos 5 e 6).

Use a conta Google da pelada, em https://console.firebase.google.com.

1. **Criar o projeto.** Nome sugerido: `ptn-scoreboard`. O Google Analytics não é necessário.
2. **Criar o banco.** Abra o Realtime Database (não o Firestore), crie o banco e escolha o modo bloqueado.
3. **Colar as regras.** Na aba de regras do banco, troque tudo pelo conteúdo de `database.rules.json` e publique.
4. **Ligar o login.** Em Authentication, ative o provedor de e-mail e senha.
5. **Criar os operadores.** Em Authentication, adicione um usuário para o simulador e outro para o app de marcação. Copie o UID de cada um.
6. **Autorizar os operadores.** Na aba de dados do banco, crie `operadores` e, dentro dele, uma chave para cada UID com o valor `true` (booleano, não texto).
7. **Pegar a configuração.** Nas configurações do projeto, registre um app da Web e copie o `firebaseConfig`. Confira se ele tem `databaseURL`.
8. **Colar a configuração** no `telao/config.js` deste repositório e no `config.js` do ptn-scoreboard-sim.

A configuração do app da Web pode ficar pública. As senhas dos operadores, não. Criar uma conta não basta para escrever: só escreve quem está em `operadores`.
