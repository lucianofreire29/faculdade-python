# Meu App — cotações

O botão “Consultar Cotações” consulta o backend Python, que faz uma requisição à AwesomeAPI para obter as cotações de compra (`bid`) de dólar, euro e bitcoin em reais. Cada resultado mostra a data de atualização informada pela API.

## Executar

No terminal, a partir da raiz do repositório:

```sh
cd front_segunda
python -m pip install -r requirements.txt
python sistemabasico.py
```

Abra http://127.0.0.1:5000 e clique no botão. Use a página servida pelo Python; abrir o HTML diretamente ou pelo Live Server não conecta a rota do backend.

O servidor usa apenas o endereço local e pode ser encerrado com Ctrl+C. Não há banco de dados nesta etapa.

## API

- Endpoint: https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL
- Documentação: https://docs.awesomeapi.com.br/api-de-moedas

A consulta precisa de internet e está sujeita aos limites e ao cache do provedor. Falhas de conexão, demora e respostas inválidas aparecem como mensagem na página. O erro `getaddrinfo failed` indica que a máquina não conseguiu resolver o endereço da API; verifique a conexão/DNS da rede.

## Arquivos estáticos

O CSS e a imagem de fundo ficam em `static/style.css` e `static/fundo.jpeg`. O Flask serve essa pasta automaticamente em `/static/`, sem uma rota para cada arquivo. No HTML, `url_for('static', filename='style.css')` gera o endereço do CSS. Dentro do CSS, `url("fundo.jpeg")` busca a imagem na mesma pasta.

## Cadastro com CustomTkinter — revisão

O arquivo `revisao_cadastro.py` contém a interface e um backend simples com SQLite.
Para executar, a partir da raiz do repositório:

```sh
python -m pip install -r front_segunda/requirements.txt
python front_segunda/revisao_cadastro.py
```

Preencha o nome e selecione o nível Básico ou Admin. Os botões **Salvar Perfil** e
**Salvar Preferências** salvam todos os campos: nome, nível, opção de notificações,
idioma, volume e modo escuro. O aplicativo mostra um aviso se o nome estiver vazio
ou se nenhum nível tiver sido selecionado.

O arquivo `cadastro.db` é criado automaticamente na pasta do código. Ao reabrir o
aplicativo, os dados salvos são carregados. Existe apenas um perfil local; salvar
novamente atualiza esse perfil. O banco não é enviado ao GitHub.

Idioma, volume e notificações são preferências armazenadas para o exercício;
não traduzem a interface, não alteram o áudio do computador e não enviam emails.
O nível Admin é um dado do cadastro, sem autenticação ou controle de acesso.
