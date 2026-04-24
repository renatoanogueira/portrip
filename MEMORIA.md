# Memória do Projeto: Portrip - Agência de Viagens

## Estado Atual (24 de Abril de 2026)
- **Decisão Tecnológica:** O projeto foi mantido em **HTML/CSS/JS puros** (Vanilla) sem a utilização de construtores de página como Elementor. Essa decisão foi tomada para manter o código super rápido e sob nosso total controle.
- **Responsividade (Mobile):** Otimizações foram concluídas. Os paddings laterais foram reduzidos, o layout do *Hero* foi centralizado para telas pequenas, os cards de destinos e depoimentos empilham de forma correta e agradável em 1 coluna no celular. As imagens e estatísticas também foram adaptadas.
- **Identidade Visual:** A logo em texto provisória foi totalmente substituída pelo arquivo da marca oficial (`logo_portrip.png`) tanto na Navbar (cabeçalho) quanto no Footer (rodapé).
- **Créditos:** Adicionada assinatura de autoria no rodapé: "Desenvolvido com ❤️ por 89Creative para levar o mundo até si." (com link direto e nova formatação).
- **Controle de Versão (Git):** O projeto foi inicializado como um repositório Git e os arquivos da versão final atual foram commitados.
- **Hospedagem:** O código está sendo integrado ao repositório no GitHub (`https://github.com/renatoanogueira/portrip.git`) e configurado para deploy automático através da **Vercel**.

## Estrutura de Arquivos Principais
- `index.html`: Contém a estrutura principal da Landing Page (One-Page). As seções têm IDs (#hero, #sobre, #destinos, etc) para a navegação suave.
- `style.css`: Arquivo com todas as estilizações e variáveis globais (`--navy`, `--gold`, etc). O design foca num visual "premium" e sofisticado. A responsividade está tratada nos blocos `@media (max-width: 768px)` no final do arquivo.
- `script.js`: (Se houver adições futuras) Usado para pequenas lógicas como animações ao fazer scroll e o menu mobile hambúrguer.
- Imagens otimizadas: `logo_portrip.png`, `hero.png`, `santorini.png`, etc.

## Próximos Passos (Se necessários no futuro)
- **Modificações de Texto/Imagens:** Basta editar o `index.html`. Qualquer nova imagem deve ser salva na raiz da pasta e referenciada nas tags `<img>` ou classes do CSS.
- **Novas Seções:** Utilizar a mesma hierarquia de `<section>` com a classe `.container` para que mantenham o alinhamento centralizado e espaçamentos padrões.
- **Publicação:** Qualquer alteração que for salva e "comitada" para o GitHub refletirá automaticamente no link oficial da Vercel em segundos. (Comandos de atualização: `git add .`, `git commit -m "sua mensagem"`, `git push`).

> [!NOTE]
> Este documento serve para garantir que possamos retornar ao desenvolvimento em qualquer momento, mantendo o padrão visual e arquitetural que estabelecemos juntos sem perder o progresso.
