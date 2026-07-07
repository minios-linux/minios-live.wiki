<a id="installing-minios"></a>
# Instalando o MiniOS

Este guia descreve as várias formas de instalar o MiniOS em dispositivos de armazenamento.

<a id="1-download-the-minios-iso-file"></a>
## 1. Baixar o arquivo ISO do MiniOS

- Baixe o arquivo ISO do MiniOS no site oficial.

<a id="2-create-a-bootable-drive"></a>
## 2. Criar um Disco de Inicialização

Escolha um dos métodos abaixo:

- [Método Original](Original-Method-pt-BR)
- [Usando o Rufus](Rufus-pt-BR) (Windows) (Recomendado)
- [Usando o UNetbootin](UNetbootin-pt-BR) (Windows/Linux/MacOS)
- [Usando o Ventoy](Ventoy-pt-BR) (Windows/Linux) (Recomendado)
- [Usando o Balena Etcher](Balena-Etcher-pt-BR) (Windows/Linux/MacOS) (Recomendado)
- [Usando o `dd`](dd-pt-BR) (Linux/MacOS) (Recomendado)
- [Usando o Drive Utility](Drive-Utility-pt-BR) (Linux) (Recomendado)
- [Usando o Instalador do MiniOS](MiniOS-Installer-pt-BR) (Recomendado, somente MiniOS)

<a id="3-booting-from-the-drive"></a>
## 3. Inicializando pelo Disco

1.  Reinicie seu computador.
2.  Selecione o disco de inicialização no menu de boot do seu computador para inicializar por ele.

<a id="4-notes"></a>
## 4. Observações

- O instalador de boot não suporta multiboot; apenas o MiniOS será inicializável pelo disco.
- Seu disco deve usar o esquema de partição `msdos` (utilize MBR, não GPT).
- O disco deve estar formatado com um dos sistemas de arquivos suportados: FAT32, NTFS, ext2, ext3, ext4, btrfs.

---


**Lembrete:** O método de instalação original não é mais a principal recomendação, pois pode ser difícil para usuários iniciantes. Ao usar o Balena Etcher, `dd` ou o Drive Utility, a partição para salvar alterações será criada automaticamente.
