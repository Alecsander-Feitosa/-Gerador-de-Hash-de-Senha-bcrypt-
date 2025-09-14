# 🔒 Gerador de Hash de Senha (bcrypt)

Este projeto é um utilitário simples em Python para **gerar hashes seguros de senha** usando o algoritmo **bcrypt**.  
Ideal para ser integrado em sistemas de autenticação, como o seu `app.py`.

---

## 🚀 Funcionalidades
- Entrada de senha protegida (sem exibir caracteres no terminal).
- Geração de hash com **bcrypt**.
- Instrução clara para reutilizar o hash em outros projetos.

---

## 📦 Tecnologias
- [Python 3](https://www.python.org/)
- [Passlib](https://passlib.readthedocs.io/en/stable/)

---

## 🔧 Instalação

Clone o repositório:
```
git clone https://github.com/Alecsander-Feitosa/-Gerador-de-Hash-de-Senha-bcrypt-/
cd -Gerador-de-Hash-de-Senha-bcrypt-
```


Crie um ambiente virtual e instale as dependências:
```
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```


▶️ Como usar
```
python hash.py
```

Digite sua senha (não aparecerá na tela) e o hash será gerado:

```
🔒 Gerador de Hash de Senha (bcrypt)

Digite a senha para gerar o hash: ********

✅ Hash gerado com sucesso!
'hashed_senha_aqui'
```




