<a id="balena-etcher"></a>
# Balena Etcher

Balena Etcher é um programa multiplataforma prático para gravar imagens ISO em unidades USB. Compatível com Windows, macOS e Linux.

<a id="important"></a>
## Importante

**Aviso:** A seleção incorreta do dispositivo causará perda de dados! Sempre confira a unidade selecionada e faça backup dos dados importantes.

<a id="drive-requirements"></a>
## Requisitos da unidade

<a id="drive-size"></a>
### Tamanho da unidade

Consulte [Guia de compatibilidade de hardware](Hardware-Compatibility-pt-BR) para ver os requisitos detalhados do sistema e os tamanhos de unidade.

<a id="preparation"></a>
## Preparação

1. Baixe Balena Etcher no [site oficial](https://www.balena.io/etcher/)
2. Instale o programa no seu sistema operacional
3. Conecte o pendrive

<a id="creating-bootable-usb-drive"></a>
## Criar um pendrive inicializável

1. Abra Balena Etcher
2. Selecione a imagem ISO do MiniOS:
   - Clique em "Flash from file"
   - Informe o caminho do arquivo ISO
3. Selecione o pendrive de destino:
   - Clique em "Select target"
   - Confira o modelo e o tamanho do dispositivo
4. Comece a gravação:
   - Clique em "Flash!"
   - Aguarde a conclusão do processo (5–15 minutos)

<a id="result-and-persistence"></a>
## Resultado e persistência

O Etcher grava a imagem em modo bruto: copia o layout da ISO para todo o dispositivo de destino. Ele não cria uma partição ext4 no espaço não utilizado, não cria uma sessão de persistência nem realiza a implantação do Instalador do MiniOS.

A persistência só é ativada quando uma entrada de inicialização ou a linha de comando do kernel a solicita e ainda requer armazenamento gravável adequado. Consulte [Modos de inicialização](Boot-Modes-pt-BR) e [Persistência do Initrd](Persistence-Internals-pt-BR) antes de confiar que as alterações serão salvas.
