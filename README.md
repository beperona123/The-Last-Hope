<div align="center">

![The Last Hope](Documentations/media/banner.png)

**Jogo de plataforma 2D em pixel art: um cientista, um planeta extinto e quebra-cabeças de levitação.**

**Português** | [English](README.en.md)

![Unity](https://img.shields.io/badge/Unity-6000.7.0f1-d6ae90?style=flat-square&logo=unity&logoColor=d6ae90&labelColor=081014)
![C#](https://img.shields.io/badge/C%23-linguagem-d6ae90?style=flat-square&logo=csharp&logoColor=d6ae90&labelColor=081014)
![Plataforma](https://img.shields.io/badge/plataforma-Windows-d6ae90?style=flat-square&labelColor=081014)
![Gênero](https://img.shields.io/badge/g%C3%AAnero-plataforma%202D-c0607a?style=flat-square&labelColor=081014)
![Jogadores](https://img.shields.io/badge/jogadores-1-c0607a?style=flat-square&labelColor=081014)

[**Baixar o jogo**](https://github.com/beperona123/The-Last-Hope/releases) · [Arquitetura](#arquitetura) · [Levitação](#levitação-por-física) · [Melhorias](#melhorias-do-projeto) · [Documentação](#documentação)

</div>

## Índice

- [Sobre o jogo](#sobre-o-jogo)
- [Galeria](#galeria)
- [Principais sistemas](#principais-sistemas)
- [Como jogar](#como-jogar)
- [Arquitetura](#arquitetura)
- [Levitação por física](#levitação-por-física)
- [Melhorias do projeto](#melhorias-do-projeto)
- [Abrir o projeto na Unity](#abrir-o-projeto-na-unity)
- [Documentação](#documentação)
- [Licença](#licença)
- [Equipe e créditos](#equipe-e-créditos)

## Sobre o jogo

**The Last Hope** é um jogo de plataforma 2D para um jogador, feito em Unity e C#, disponível em **português e inglês**. Você controla Cassius, um cientista de outro planeta que explora Domum, um mundo pós-apocalíptico cujos habitantes foram extintos, para descobrir o que aconteceu. No caminho enfrenta quebra-cabeças, armadilhas e desastres naturais.

O jogo liga a exploração irresponsável dos recursos naturais aos desastres ambientais que destruíram o planeta, e destaca a importância da conservação e do uso sustentável da natureza.

Foi o trabalho de conclusão de curso (TCC) de Tecnologia em Jogos Digitais na Faculdade Impacta de Tecnologia (2019), desenvolvido por uma equipe de quatro pessoas. Depois do TCC, atualizei o projeto da Unity 2018.4.5f1 para a **Unity 6000.7.0f1** e reorganizei o código. A build original do TCC continua na [release `v1.0.0-alpha`](https://github.com/beperona123/The-Last-Hope/releases).

## Galeria

<div align="center">

<img src="Documentations/media/gameplay-levitacao.gif" width="100%" alt="Cassius anda, pula e move um tronco com a levitação">

<img src="Documentations/media/01-menu-principal.png" width="49%" alt="Menu principal"> <img src="Documentations/media/02-tutorial.png" width="49%" alt="Fase tutorial">
<img src="Documentations/media/03-capitulo2-lava.png" width="49%" alt="Capítulo 2, área da lava"> <img src="Documentations/media/04-capitulo2-usina.png" width="49%" alt="Capítulo 2, interior da usina">

</div>

## Principais sistemas

- **Movimento do personagem:** andar, pular e subir escadas, com rampas suaves e morte por queda de grande altura.
- **Levitação:** o jogador pega objetos do cenário com o mouse e os move e gira para resolver quebra-cabeças.
- **Quebra-cabeças:** combinam levitação, itens e mecanismos do cenário.
  - terminais de senha e perguntas de sim ou não
  - válvulas que abrem passagem quando giradas na combinação certa
  - terminal da usina que destrava portas emperradas e caixas de metal
- **Diálogos:** texto digitado com retrato de quem fala, fila de falas e textos nos dois idiomas.
- **Inventário e itens:** coleta de itens com `E`, descrição de cada um e itens que liberam portas e quebra-cabeças da mesma área. O inventário não é salvo: começa vazio em cada área.
- **Checkpoints e progresso salvo:** o jogo grava só o nome da última área alcançada, e os botões Continuar e Carregar voltam a ela.
- **Menus e idioma:** menu principal, pausa, opções de idioma e volume, créditos e tela de como jogar.
- **Áudio:** música que continua entre as áreas e volume ajustável.
- **Perigos do cenário:** gêiseres temporizados, gotas de lava, lava que sobe e rochas de magma lançadas quando o jogador passa por um ponto.

## Como jogar

A build original do TCC (Unity 2018.4.5f1, para Windows) está disponível em [**Releases**](https://github.com/beperona123/The-Last-Hope/releases); siga o `HowToInstall.txt` para instalar. As melhorias e correções pós-TCC estão no código-fonte deste repositório (Unity `6000.7.0f1`), que pode ser executado direto pelo editor conforme [Abrir o projeto na Unity](#abrir-o-projeto-na-unity).

| Ação | Entrada |
| --- | --- |
| Mover | `A` / `D` ou setas `←` / `→` |
| Agarrar ou soltar a escada | `E`, perto da escada |
| Subir ou descer a escada | `W` / `S` ou setas `↑` / `↓` |
| Pular | `Espaço` |
| Interagir, pegar ou ler | `E` |
| Avançar diálogo | `Espaço` ou `Enter` |
| Pegar e mover objeto (levitação) | Botão esquerdo do mouse, depois mova o mouse |
| Girar o objeto levitando | Roda do mouse |
| Soltar o objeto | Botão esquerdo do mouse novamente |
| Inventário | `I` |
| Pausa | `Esc` |

A arma gravitacional de Cassius gira para o cursor, então mire com o mouse enquanto anda.

## Arquitetura

A Unity divide o jogo em cenas: cada área é uma cena com seus objetos e scripts em C#, organizados em pastas por tema (personagem, quebra-cabeças, diálogos, itens, mundo, interface, áudio e progresso salvo). Os componentes se comunicam por referências configuradas no editor, busca de objetos na cena e persistência local de progresso e preferências.

### Game loop

Em cada área, Cassius **explora** o cenário, **lê** as falas e descrições que contam o que aconteceu, **levita** objetos, **resolve quebra-cabeças** e **evita perigos**, até pegar o que procura e entrar na próxima área, que grava o progresso.

<div align="center">

<img src="Documentations/media/gameloop-pt.svg" alt="Ciclo do jogo: explorar a área, ler o cenário, levitar objetos, resolver quebra-cabeças, evitar perigos e avançar para a próxima área. Se Cassius morre, volta ao último checkpoint." width="100%">

</div>

Se Cassius morre (queda de grande altura, lava ou outro obstáculo mortal), aparece a tela de fim de jogo, com a opção de voltar ao último checkpoint salvo ou ao menu principal. O jogo guarda só o nome da área, então a área volta a ser carregada do começo, com os itens de volta no cenário e o inventário vazio.

### Como os sistemas conversam

```mermaid
flowchart LR
    Jogador["Teclado e mouse"]
    Cenario["Cenário"]
    Menus["Menus"]
    subgraph NUCLEO["Cassius e o mundo"]
        Movimento["Movimento"]
        Levitacao["Levitação"]
        Puzzles["Quebra-cabeças"]
        Inventario["Inventário"]
        Dialogos["Diálogos"]
    end
    Save["Progresso salvo"]
    Jogador -->|"andar e pular"| Movimento
    Jogador -->|"pegar e girar"| Levitacao
    Levitacao -->|"move objetos"| Puzzles
    Puzzles -->|"pedem itens"| Inventario
    Cenario -->|"perigos"| Movimento
    Cenario -->|"gatilhos"| Dialogos
    Cenario -->|"itens"| Inventario
    Cenario -->|"checkpoint"| Save
    Menus -->|"Continuar"| Save
```

## Levitação por física

A levitação usa a física da Unity em vez de mover o objeto direto para o cursor:

- **Velocidade proporcional à distância:** a cada quadro o objeto recebe uma velocidade igual à distância até o cursor vezes 2. Longe do cursor ele acelera, perto dele desacelera, e o movimento fica suave, sem teleporte.
- **Colisão preservada:** como quem move o objeto é o motor de física, ele continua batendo no cenário e em outros objetos.
- **Rotação sob controle:** enquanto levita, o objeto não gira sozinho; só gira em passos de 5° pela roda do mouse. Ao soltar, a velocidade é zerada e ele volta a obedecer à física normal.
- **Mira suave:** a arma gravitacional de Cassius gira até o cursor por interpolação, em vez de saltar de uma posição para outra.
- **Regras para não quebrar os quebra-cabeças:** só se levita com Cassius em chão firme e fora de diálogos. Um objeto em que Cassius está em pé não pode ser levitado (cada objeto lança raios curtos acima e nas laterais para checar o que está apoiado nele). E um objeto pesado e rápido que atinge Cassius o mata; o limite de velocidade depende da massa do objeto.
- **Feedback visual:** o objeto levitando fica azulado e o cursor some até soltá-lo.

## Melhorias do projeto

Mudanças feitas depois do TCC, registradas em pull requests no repositório:

- **Atualização da engine, com histórico:** o projeto foi da Unity 2018.4.5f1 para a 6000.7.0f1, e o estado original do TCC continua na tag [`v1.0-tcc-2018.4.5f1`](https://github.com/beperona123/The-Last-Hope/tree/v1.0-tcc-2018.4.5f1).
- **Código organizado por tema:** os scripts passaram de uma pasta única para pastas e namespaces por domínio, movidos junto com seus arquivos `.meta`, então nenhuma cena ou prefab perdeu referência.
- **Progresso salvo em JSON:** o save antigo era binário (`BinaryFormatter`); agora é um arquivo de texto legível, e um save antigo incompatível é tratado como "sem save" em vez de travar o jogo.
- **Correções de estabilidade:** as rotinas de morte e de vídeo não disparam duas vezes, os botões do inventário são ligados uma única vez, as cenas e as configurações de build apontam para as telas corretas e scripts sem uso foram removidos.
- **Repositório limpo:** licença adicionada, pasta do editor fora do versionamento, sprites antigos e logs de depuração removidos.

## Abrir o projeto na Unity

1. Instale o [Git LFS](https://git-lfs.com/) e rode `git lfs install` uma vez; áudio, imagens e vídeos são guardados com ele.
2. Clone o repositório: `git clone https://github.com/beperona123/The-Last-Hope.git`
3. Instale a **Unity `6000.7.0f1`** pelo Unity Hub e adicione a pasta do projeto.
4. Abra a cena `Assets/Scenes/MainMenu.unity` (ou `FaseTutorial.unity` para ir direto ao tutorial) e clique em **Play**.

## Documentação

A documentação técnica atualizada do código está em `docs/`, e os documentos históricos escritos durante o TCC (que descrevem o planejamento original) estão em `Documentations/`.

| Documento | Descrição |
| --- | --- |
| [Arquitetura](docs/arquitetura.md) | Visão geral dos módulos, fluxo de cenas, game loop e acoplamentos do projeto na Unity. |
| [Sistemas Core](docs/sistemas.md) | Movimento, levitação por física, save em JSON, diálogos, inventário, áudio e pausa. |
| [Entidades e perigos](docs/entidades.md) | Quebra-cabeças, terminais, válvulas, perigos do cenário e gatilhos de progressão. |
| [GDD.pdf](Documentations/GDD.pdf) | Documento de design do TCC: conceito, mecânicas, história, personagens, fases e referências. |
| [Plano de Teste](<Documentations/Plano de Teste - The Last Hope - Bernardo Gara Perona.pdf>) | Como o jogo foi testado no TCC e o que se esperava de cada teste. |
| [Métricas QGM](<Documentations/Métricas de The Last Hope a partir da técnica QGM.pdf>) | Métricas de teste definidas com a técnica QGM no TCC. |

## Licença

Este repositório está sob a licença Creative Commons Atribuição-NãoComercial-CompartilhaIgual 4.0 Internacional (CC BY-NC-SA 4.0). O texto completo está em [LICENSE.txt](LICENSE.txt).

## Equipe e créditos

| Integrante | Contribuição |
| --- | --- |
| **Bernardo Gará Perona** ([@beperona123](https://github.com/beperona123)) | Scripts (C#), diálogos, level design e implementação na Unity. Autor de todos os documentos em `Documentations/`. |
| **Alex Ferreira Macedo** | Arte 2D e parte do roteiro. |
| **Lucas de Oliveira Fernandes** | Arte 2D e parte do roteiro. |
| **Ehlmer Gustavo Correa Moraes da Silva** | Design de som e música. |
