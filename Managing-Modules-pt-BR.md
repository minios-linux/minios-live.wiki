<a id="managing-modules"></a>
# Gerenciando módulos

Gerenciador de módulos MiniOS é o aplicativo gráfico para inspecionar, criar e gerenciar MiniOS módulos `.sb`. Ele possui dois ambientes de trabalho: **Módulos** para composição do sistema e **Criar** para criação de novos módulos.

Inicie-o pelo menu de aplicativos ou execute:

```bash
minios-module-manager
```

O aplicativo em si roda como seu usuário de desktop. Ele solicita autenticação de administrador apenas quando uma operação requisitada exige isso.

<a id="running-now-and-next-boot"></a>
## Em execução agora e no próximo boot

O workspace de Módulos mantém duas visualizações separadas:

- **Em Execução Agora** é o conjunto ordenado de módulos que atualmente compõem o sistema em uso.
- **Próximo Boot** é o conjunto ordenado selecionado pelas regras atuais de boot MiniOS.

Alterar uma visualização não muda silenciosamente a outra. Por exemplo, **Ativar para Esta Sessão** afeta apenas o sistema em execução, enquanto **Adicionar ao Próximo Boot** copia um módulo para o armazenamento durável de módulos sem ativá-lo imediatamente.

Para as regras autoritativas de boot, incluindo níveis de origem candidatos, substituição exata de basename, ordenação numérica e filtragem por `load=`, `noload=` e `bext=`, consulte [Carregamento de módulos Initrd](Module-Loading-pt-BR). Esse guia também explica por que Em Execução Agora e Próximo Boot podem ser diferentes.

A ativação e desativação em tempo de execução estão disponíveis somente quando o sistema de arquivos raiz está usando AUFS atualmente. Elas não estão disponíveis em um root OverlayFS, mesmo que o kernel ofereça suporte a AUFS. Módulos base não podem ser desativados pelo aplicativo.

Alterações para o próximo boot estão disponíveis apenas quando MiniOS encontra um armazenamento de módulos durável e gravável adequado. Módulos base e módulos em armazenamento somente leitura ou volátil não podem ser removidos. Filtros de boot como `load`, `noload` e `bext` ainda determinam quais módulos são selecionados.

<a id="inspecting-a-module"></a>
## Inspecionando um módulo

Selecione um módulo para ver seu código-fonte, tamanho compactado e conteúdo do sistema de arquivos. Se o arquivo de origem estiver disponível, **Extrair para Pasta** cria um novo diretório com os arquivos do módulo.

A inspeção não exige privilégios de administrador. **Extrair para Pasta** solicita autenticação de administrador para manter proprietários, permissões e arquivos especiais. A extração nunca substitui um destino existente nem altera o módulo de origem.

Você também pode abrir um arquivo local `.sb` pelo gerenciador de arquivos. Abrir um arquivo apenas inspeciona; não ativa nem adiciona ao Próxima Inicialização.

<a id="creating-a-module"></a>
## Criando um módulo

O espaço de trabalho Criar utiliza um fluxo de **Configurar**, **Revisar**, **Executar**, e **Resultado**. Um módulo criado com sucesso permanece como um arquivo no local de saída. Ele não é ativado nem adicionado automaticamente à Próxima Inicialização.

Os métodos disponíveis são:

- **Pacotes** instala pacotes de repositório e arquivos locais selecionados `.deb`, incluindo suas dependências, em um ambiente de build isolado MiniOS. A instalação de pacotes exige autenticação de administrador.
- **Script de Instalação** executa um script revisado sem terminal interativo. Uma pasta inicial opcional pode fornecer arquivos iniciais. O script é executado com privilégios de administrador, mas não é armazenado no módulo resultante.
- **Chroot Interativo** abre um shell root temporário no terminal embutido. Digite `exit` ao finalizar, então crie o módulo, reabra o shell ou descarte as alterações. Fechar ou descartar a sessão não altera o sistema em execução.
- **Pasta** empacota o conteúdo de um diretório existente. O diretório de origem não é aninhado dentro do módulo. O fluxo gráfico solicita autenticação de administrador para ler arquivos protegidos e preservar atributos do sistema de arquivos; a origem permanece inalterada. Pastas extraídas com preservação de propriedade são reconhecidas automaticamente e mantêm seus proprietários. Para uma pasta extraída antiga sem registro de origem, selecione **Preservar propriedade da origem** se for necessário manter os proprietários.
- **Alterações da Sessão Atual** captura arquivos elegíveis e exclusões da camada gravável atual da sessão. Utiliza a política padrão MiniOS `savechanges` , que omite logs, caches, dados de boot e caminhos temporários de runtime. Ler toda a camada gravável exige autenticação de administrador.

Escolha um novo caminho de saída para cada fluxo de trabalho. Arquivos existentes nunca são sobrescritos. O progresso e diagnósticos do backend permanecem visíveis durante a operação, e a captura da sessão atual pode ser cancelada.

Para outras pastas, o fluxo padrão Pasta altera os IDs de usuário e grupo comuns (1000–60000) para root fora de `/home` e `/opt`, mantém os IDs de sistema e torna diretórios padrão de nível superior pertencentes ao root. Propriedade perdida em uma extração anterior sem privilégios não pode ser recuperada por esta opção.

Alterações da Sessão Atual são voltadas para uma captura padrão prática, não para revisão de cada caminho incluído. Uma camada gravável ativa pode conter dados pessoais ou confidenciais. Para políticas explícitas de `exact`, `clean`, ou seleção de caminhos para privacidade, utilize o fluxo de linha de comando `savechanges` descrito em [Capturar alterações da sessão atual](Managing-Modules-pt-BR#capture-current-session-changes).

<a id="drag-and-drop"></a>
## Arrastar e soltar

Arrastar e soltar apenas preenche um campo de entrada ou abre a inspeção:

- Um módulo abre seus detalhes.
- Arquivos `.deb` são adicionados a Pacotes.
- Um diretório é selecionado para Pasta.
- Outro arquivo comum é selecionado como Script de Instalação.

Soltar um item não executa código nem altera Em Execução Agora ou Próximo Boot.

<a id="related-documentation"></a>
## Documentação relacionada

- [Criando módulos](Managing-Modules-pt-BR#creating-modules)
- [Carregamento de módulos no initrd](Module-Loading-pt-BR)
- [Modos de boot](Boot-Modes-pt-BR)
- [Compondo imagens ISO pela linha de comando](Creating-Custom-MiniOS-Images-pt-BR#composing-minios-iso-images-from-the-command-line)
- [Parâmetros de boot](Boot-Parameters-pt-BR)

<a id="creating-modules"></a>
## Criando módulos

Os módulos MiniOS são imagens de sistema de arquivos SquashFS somente leitura, normalmente nomeadas com a extensão `.sb`. Na inicialização, o MiniOS organiza os módulos selecionados em um sistema de arquivos raiz em camadas. Arquivos em uma camada de maior prioridade podem complementar ou ocultar arquivos das camadas inferiores. Esse pipeline modular ao vivo faz parte da arquitetura definidora do MiniOS, descrita em [Sobre MiniOS](About-MiniOS-pt-BR) e [Modos de boot](Boot-Modes-pt-BR). Após a conversão nativa, o root em camadas `.sb` é substituído por um sistema de arquivos Debian tradicional e gravável. O software de gerenciamento de módulos MiniOS é removido porque os fluxos de trabalho de módulos deixam de se aplicar, enquanto o ambiente de área de trabalho selecionado e os aplicativos comuns permanecem instalados como pacotes normais.

Este guia documenta os fluxos de trabalho atuais do MiniOS Tools na linha de comando. Para o aplicativo gráfico, consulte o [Gerenciador de módulos MiniOS](Managing-Modules-pt-BR). Para o processo completo de construção de imagem e arquitetura do sistema, veja [Construindo MiniOS](Building-MiniOS-pt-BR). As listas de pacotes usadas durante a construção do MiniOS são descritas na [documentação CondinAPT](CondinAPT-pt-BR).

<a id="safety-and-privilege-boundaries"></a>
### Limites de segurança e privilégios

Nem toda operação de módulo exige root:

| Operação | Privilégio |
|---|---|
| Listar em Execução Agora ou Próxima Inicialização com `sb` | Sem root |
| Inspecionar um módulo com `sb inspect` | Sem root |
| Conversão comum de linha de comando `dir2sb` e `sb2dir` | Sem root |
| Preservar propriedade ou permitir arquivos especiais durante a conversão | Root |
| Build com `apt2sb`, `script2sb` ou `chroot2sb` | Root |
| Capturar a sessão com `savechanges` | Root |
| Ativar, desativar, adicionar à Próxima Inicialização ou remover da Próxima Inicialização | Root |

Os construtores usam uma união isolada e não instalam pacotes nem alterações de script no root em execução. A criação também não ativa o resultado nem o seleciona para a próxima inicialização.

Os fluxos gráficos Pasta e Extrair para Pasta solicitam autenticação de administrador para lidar com arquivos protegidos e preservar atributos do sistema de arquivos.

Conversores e construtores atuais utilizam publicação sem substituição. Um destino já existente, incluindo links simbólicos, não é sobrescrito. Escolha um novo caminho de saída ou revise e remova manualmente a saída antiga.

Use a saída `--help` de cada comando como referência da versão instalada. As opções padrão de compactação do construtor são `zstd` (padrão), `gzip` , `lzo` e `xz`; `dir2sb` também suporta `lz4`.

<a id="module-names-and-filter-levels"></a>
### Nomes de módulos e níveis de filtro

Os nomes geralmente começam com um número como `06-browser.sb` porque a ordem das camadas afeta a resolução de conflitos. Um módulo deve conter caminhos relativos à raiz do sistema, como `usr/bin/example`, e não um diretório extra contendo essa árvore.

Para detalhes sobre os níveis de origem candidatos, comportamento de colisão de basename, ordenação numérica e as semânticas de `bext=`, `load=` e `noload=`, consulte [Carregamento de módulos Initrd](Module-Loading-pt-BR). Em especial, use um basename único, a menos que o módulo seja destinado a substituir o slot de mesmo nome de um nível de origem anterior.

A opção `--level LEVEL` em `apt2sb`, `script2sb` e `chroot2sb` limita as camadas base usadas para construir a união de build. Com `--level 3`, camadas numeradas até `03` são usadas e camadas com números maiores são filtradas. Isso pode tornar um módulo menos dependente de camadas opcionais superiores, ao custo de incluir mais dependências no resultado.

<a id="create-a-module-from-packages"></a>
### Criar um módulo a partir de pacotes

`apt2sb` instala pacotes de repositório ou arquivos `.deb` locais legíveis em uma união de build privada e captura o resultado. Requer uma sessão ao vivo do MiniOS compatível e root.

```bash
sudo apt2sb install chromium chromium-sandbox
sudo apt2sb install -y --level 3 -n 06-browser.sb chromium chromium-sandbox
sudo apt2sb install -y --no-install-recommends ./example_amd64.deb -n 06-example.sb
```

Sem `--name`, o nome de saída é derivado do primeiro pacote. Opções úteis do APT incluem `--install-recommends`, `--no-install-recommends`, `--install-suggests`, `--no-install-suggests`, `--allow-downgrades` e `--target-release RELEASE`. A opção de release-alvo se aplica apenas a `install`.

Para capturar upgrades de pacotes já instalados:

```bash
sudo apt2sb upgrade -y -n upgrades.sb
```

<a id="create-a-module-from-a-script"></a>
### Criar um módulo a partir de um script

`script2sb` copia um script de instalação para um chroot privado, torna-o executável, executa como root sem terminal interativo, remove o script e registra as alterações resultantes no sistema de arquivos. Se o script falhar, nenhum módulo será criado.

```bash
sudo script2sb --script ./install-example.sh -n 06-example.sb
sudo script2sb --script ./install-example.sh --directory ./seed-root --level 3 -n 06-example.sb
```

O parâmetro opcional `--directory DIR` copia todo o conteúdo da origem, incluindo arquivos ocultos, para a raiz do módulo antes da execução do script. Organize o diretório seed como uma árvore de sistema de arquivos:

```text
seed-root/
`-- usr/
    `-- share/
        `-- applications/
            `-- example.desktop
```

Revise o script antes de executá-lo. Ele será executado com privilégios de administrador e pode rodar comandos arbitrários. Use `chroot2sb` em vez disso, caso a instalação exija prompts ou intervenção manual.

<a id="create-a-module-interactively"></a>
### Criar um módulo interativamente

`chroot2sb` cria uma união de build privada e abre um shell root dentro dela. Instale pacotes ou edite arquivos e, ao sair do shell, as alterações serão registradas:

```bash
sudo chroot2sb --level 3 -n 06-custom.sb
sudo chroot2sb --directory ./seed-root -c xz -n 06-custom.sb
```

Os comandos digitados no shell não são reaplicados ao carregar o módulo; o módulo é um snapshot do estado final do sistema de arquivos. O histórico do shell é removido do resultado. Se nenhum nome for informado, o nome gerado usará a data e hora atuais.

O ciclo de vida dividido de `prepare`, `shell`, `finish` e `cancel` existe para interfaces gráficas protegidas. Para uso normal no terminal, utilize o comando interativo único mostrado acima.

<a id="create-a-module-from-a-directory"></a>
### Criar um módulo a partir de um diretório

`dir2sb` empacota o conteúdo de um diretório preparado em um novo módulo. Ambos os operandos são obrigatórios:

```bash
dir2sb my-app-root 06-my-app.sb
dir2sb --comp xz my-app-root 06-my-app-xz.sb
```

A conversão comum é sem root. Mantém a origem inalterada, altera os IDs de usuário e grupo comuns (1000–60000) para root fora de `/home` e `/opt`, mantém IDs de sistema e torna diretórios padrão de nível superior pertencentes ao root. Rejeita nós de dispositivo, sockets e FIFOs, e nunca sobrescreve o destino. `--keep-ownership` preserva todos os proprietários da origem e `--allow-special` permite arquivos especiais; ambos exigem root.

`sb2dir` grava `.minios-module-origin.json` no diretório extraído. Se a extração preservou a propriedade, `dir2sb` reconhece esse registro e preserva automaticamente proprietários e arquivos especiais ao reempacotar; o registro em si não é incluído no novo módulo. Um diretório extraído sem preservação de propriedade não pode ser reempacotado, pois os proprietários originais não são mais conhecidos. Extraia o módulo original novamente com as opções privilegiadas.

<a id="capture-current-session-changes"></a>
### Capturar alterações da sessão atual

`savechanges` lê a camada gravável autoritativa de uma sessão MiniOS em execução. É necessário ser root porque essa camada pode conter arquivos acessíveis apenas ao root. O local padrão das alterações é detectado automaticamente:

```bash
sudo savechanges session-changes.sb
sudo savechanges --comp xz session-changes-xz.sb
```

Sem `--profile`, a política histórica MiniOS omite diretórios vazios, caches, logs, dados de boot, caminhos de runtime, pseudo-filesystems e arquivos de sessão e sistema selecionados. Isso é conveniente para criação tradicional de módulos, mas não é uma garantia explícita de privacidade.

Os perfis explícitos são:

- `exact` preserva alterações representáveis, incluindo dados de usuário, logs, caches, arquivos de identidade, credenciais e metadados de exclusão suportados. Objetos de sistema de arquivos não suportados são rejeitados em vez de serem descartados silenciosamente.
- `clean` utiliza uma lista restrita de caminhos orientada a software. Exclui dados de home e root, logs, caches, identidades, configuração de rede, credenciais, configurações arbitrárias de sistema e `/usr/local`. Reduz a exposição de privacidade, mas não garante que um arquivo de software permitido não contenha segredos.
- `selected` inclui apenas caminhos relativos revisados a partir de um arquivo de inventário e seleção. Exclusões explícitas têm prioridade. Este é o perfil adequado quando o módulo deve conter um subconjunto controlado das alterações da sessão.

Exemplos:

```bash
sudo savechanges --profile exact exact-session.sb
sudo savechanges --profile clean --comp xz software-session.sb
sudo savechanges --inventory-json session-inventory.json
sudo savechanges --profile selected --selection selection.json selected-session.sb
```

Um arquivo de seleção tem esta estrutura JSON rígida:

```json
{
  "product_kind": "minios-session-selection",
  "schema_version": 1,
  "include_paths": ["etc/default", "opt/my-app"],
  "exclude_paths": ["opt/my-app/private"]
}
```

Os caminhos são normalizados, não vazios e relativos à raiz das alterações. Gere e revise o inventário primeiro; cada inclusão deve corresponder aos dados do inventário. O inventário registra metadados como caminho, tipo, categoria, sensibilidade e tamanho, mas não lê ou emite conteúdo de arquivos, alvos de links simbólicos ou valores secretos. Saídas de perfil explícito e inventários são modo `0600`; módulos de política legada são modo `0644`.

A captura da sessão pode manter exclusões de arquivos suportadas e opacidade de diretórios para o backend ativo AUFS ou OverlayFS. Montagens de runtime, sistemas de arquivos aninhados, controle da união e o próprio resultado são excluídos. Um destino existente nunca é substituído.

<a id="inspect-and-extract-modules"></a>
### Inspecionar e extrair módulos

Inspecione um módulo sem montar ou extrair:

```bash
sb inspect 06-example.sb
sb inspect 06-example.sb --json
```

A inspeção é sem root e também funciona fora de uma sessão MiniOS em execução.

Extraia um módulo para um novo diretório:

```bash
sb2dir 06-example.sb example-root
```

A extração comum é sem root e não modifica a origem. O diretório de destino não deve existir. Arquivos especiais são rejeitados, a menos que `--allow-special` seja solicitado com privilégio suficiente.

Para um diretório que possa ser reempacotado fielmente, extraia com privilégios de administrador e mantenha propriedade e arquivos especiais:

```bash
sudo sb2dir --keep-ownership --allow-special 06-example.sb example-root
```

A extração registra a origem do módulo em `.minios-module-origin.json` dentro do novo diretório. A extração sem root registra que a propriedade não foi preservada; esse diretório não pode ser devolvido para `dir2sb`. Mantenha o registro de origem com uma extração privilegiada até o reempacotamento.

Diretórios produzidos pelos atuais `sb2dir` são diretórios comuns. `rmsbdir` , `sb rm` e `sb rmdir` são comandos de compatibilidade obsoletos que sempre recusam remoção; não desmontam nem excluem nada recursivamente. Revise um caminho extraído e seu conteúdo antes de removê-lo com ferramentas padrão do sistema de arquivos.

<a id="manage-running-and-next-boot-modules"></a>
### Gerenciar módulos em execução e na próxima inicialização

Em Execução Agora e Próxima Inicialização são composições independentes. Veja [construção de união e ativação em tempo de execução](Module-Loading-pt-BR#union-construction) para entender o limite entre boot e runtime e por que as duas listas podem ser diferentes.

Liste os módulos realmente compondo o root atual AUFS ou OverlayFS, da menor para a maior prioridade:

```bash
sb list
sb list --json
```

Liste os módulos selecionados pelas regras de boot atuais:

```bash
sb next-boot
sb next-boot --json
```

Essas consultas são sem root. As regras canônicas de [prioridade de candidatos e substituição](Module-Loading-pt-BR#candidate-tiers) determinam qual origem fornece cada nome-base da Próxima Inicialização.

Para disponibilizar um módulo de usuário na próxima inicialização:

```bash
sudo sb next-boot add 50-extra.sb
```

MiniOS utiliza armazenamento gravável durável adequado, prepara e valida a cópia, e publica de forma atômica sem substituir um módulo existente. O nome do arquivo deve atender aos filtros de boot atuais. Remova um módulo de usuário selecionado pelo nome-base exato:

```bash
sudo sb next-boot remove 50-extra.sb
```

A remoção é recusada para módulos base e módulos em fontes somente leitura ou voláteis.

A ativação em tempo de execução é uma operação separada, válida apenas para a sessão atual:

```bash
sudo sb activate 50-extra.sb
sudo sb deactivate 50-extra.sb
```

A ativação e desativação só funcionam quando `/` está atualmente em uma união AUFS. Não estão disponíveis em OverlayFS, e o suporte do kernel AUFS sozinho não é suficiente. Nenhum dos comandos altera a Próxima Inicialização.

O despachante de conversão de compatibilidade exige ambos os operandos:

```bash
sudo sb conv my-app-root 06-my-app.sb
sudo sb conv 06-my-app.sb example-root
```

O uso direto de `dir2sb` e `sb2dir` é preferível, pois a conversão comum pode ser feita sem root.

<a id="related-documentation-1"></a>
### Documentação relacionada

- [Gerenciador de módulos MiniOS](Managing-Modules-pt-BR)
- [Carregamento de módulos Initrd](Module-Loading-pt-BR)
- [Modos de inicialização](Boot-Modes-pt-BR)
- [Reconstruindo imagens ISO](Creating-Custom-MiniOS-Images-pt-BR)
- [Compilando MiniOS](Building-MiniOS-pt-BR)
- [Parâmetros de inicialização](Boot-Parameters-pt-BR)
