#!/usr/bin/env bash
# Comandos do exemplo da aula 18 (rode no terminal, dentro da pasta do SEU projeto).
# Troque a URL do remote pelo endereço do repositório da sua equipe.
git init                               # cria o repositório local
git status                             # mostra o que mudou
git add .                              # prepara as alterações para o commit
git commit -m "Adiciona pré-processamento e modelo base"
git branch -M main                     # nomeia a ramificação principal
git remote add origin https://github.com/usuario/projeto-ml.git
git push -u origin main                # envia para o GitHub
git pull                               # traz as alterações dos colegas
git log --oneline                      # histórico resumido
git checkout -b nova-ideia             # cria e muda para uma nova ramificação (branch)
