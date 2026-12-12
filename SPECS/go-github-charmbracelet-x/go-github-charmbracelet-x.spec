# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/charmbracelet/x

%global go_submodules %{expand:
github.com/charmbracelet/x/ansi 0.11.10
github.com/charmbracelet/x/cellbuf 0.0.15+git20261128.ee8f503
github.com/charmbracelet/x/colors 0+git20261213.ee8f503
github.com/charmbracelet/x/conpty 0.2.0
github.com/charmbracelet/x/editor 0.2.0
github.com/charmbracelet/x/errors 0+git20261213.ee8f503
github.com/charmbracelet/x/etag 0.2.0
github.com/charmbracelet/x/exp/charmtone 0.1.1
github.com/charmbracelet/x/exp/golden 0.1.0
github.com/charmbracelet/x/exp/higherorder 0+git20261213.ee8f503
github.com/charmbracelet/x/exp/maps 0+git20261213.ee8f503
github.com/charmbracelet/x/exp/open 0.1.1+git20261128.ee8f503
github.com/charmbracelet/x/exp/ordered 0.1.0+git20261128.ee8f503
github.com/charmbracelet/x/exp/slice 0.1.0
github.com/charmbracelet/x/exp/strings 0.1.0
github.com/charmbracelet/x/exp/teatest 0+git20261213.ee8f503
github.com/charmbracelet/x/exp/teatest/v2 2.0.0~git20261213.ee8f503
github.com/charmbracelet/x/exp/toner 0+git20261213.ee8f503
github.com/charmbracelet/x/gitignore 0+git20261213.ee8f503
github.com/charmbracelet/x/input 0.3.7+git20261128.ee8f503
github.com/charmbracelet/x/json 0.2.0
github.com/charmbracelet/x/mosaic 0+git20261213.ee8f503
github.com/charmbracelet/x/pony 0+git20261213.ee8f503
github.com/charmbracelet/x/powernap 0.1.7
github.com/charmbracelet/x/sshkey 0.2.1+git20261128.ee8f503
github.com/charmbracelet/x/term 0.2.2
github.com/charmbracelet/x/termios 0.1.1+git20261128.ee8f503
github.com/charmbracelet/x/vt 0.1.1
github.com/charmbracelet/x/vttest 0+git20261213.ee8f503
github.com/charmbracelet/x/wcwidth 0+git20261213.ee8f503
github.com/charmbracelet/x/windows 0.2.2+git20261128.ee8f503
github.com/charmbracelet/x/xpty 0.1.4
}

Name:           go-github-charmbracelet-x
Version:        0+git20261128.ee8f503
Release:        %autorelease
Summary:        Charm experimental packages
License:        MIT
URL:            https://github.com/charmbracelet/x
# Module: github.com/charmbracelet/x/ansi@v0.11.10
#!RemoteAsset:  sha256:2abd6eca05456475e5b9ae68c28a829cfa00ae16918e0efadba01220a0801df8
Source0:        https://proxy.golang.org/github.com/charmbracelet/x/ansi/@v/v0.11.10.zip#/module-0-v0.11.10.zip
# Module: github.com/charmbracelet/x/cellbuf@v0.0.16-0.20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:5b7aa0aebc8fbf3b10a52d6c7efff2ce8682c88fdf78fab41d6672d826cce8e2
Source1:        https://proxy.golang.org/github.com/charmbracelet/x/cellbuf/@v/v0.0.16-0.20261118134922-ee8f5034ce23.zip#/module-1-v0.0.16-0.20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/colors@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:043491a727d7228d1cc0710326605b7dafd2230c1d9fc85f2f8f63b05cc1f2a8
Source2:        https://proxy.golang.org/github.com/charmbracelet/x/colors/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-2-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/conpty@v0.2.0
#!RemoteAsset:  sha256:ddffcf3a0fa96dba80867713caac0463975e0fd9a7882bbf53db1fda7aeebf51
Source3:        https://proxy.golang.org/github.com/charmbracelet/x/conpty/@v/v0.2.0.zip#/module-3-v0.2.0.zip
# Module: github.com/charmbracelet/x/editor@v0.2.0
#!RemoteAsset:  sha256:4743c2803bfc0a2d60541a2dc2233982fb1d3186c79a57064528141731223208
Source4:        https://proxy.golang.org/github.com/charmbracelet/x/editor/@v/v0.2.0.zip#/module-4-v0.2.0.zip
# Module: github.com/charmbracelet/x/errors@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:0321b94b91332c1929bbcea03911ff1bca81b8340080d7090db278933e2bcd57
Source5:        https://proxy.golang.org/github.com/charmbracelet/x/errors/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-5-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/etag@v0.2.0
#!RemoteAsset:  sha256:5c0e75bb2660402cabe98766381b5164d96910c939c9251729f1ec7950173c86
Source6:        https://proxy.golang.org/github.com/charmbracelet/x/etag/@v/v0.2.0.zip#/module-6-v0.2.0.zip
# Module: github.com/charmbracelet/x/exp/charmtone@v0.1.1
#!RemoteAsset:  sha256:00993bdd55e73b7bc46796105586a3c1e96fb8584029f06f2e1150317589eb8a
Source7:        https://proxy.golang.org/github.com/charmbracelet/x/exp/charmtone/@v/v0.1.1.zip#/module-7-v0.1.1.zip
# Module: github.com/charmbracelet/x/exp/golden@v0.1.0
#!RemoteAsset:  sha256:3075fe3bb51cfdf69f44e7f1b2f586da4a089711b7ac83b65c3737cb725ce646
Source8:        https://proxy.golang.org/github.com/charmbracelet/x/exp/golden/@v/v0.1.0.zip#/module-8-v0.1.0.zip
# Module: github.com/charmbracelet/x/exp/higherorder@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:04adc51fa1031b6a616d79c3bea17f08ac34b894a3d14d97235800dab00f9436
Source9:        https://proxy.golang.org/github.com/charmbracelet/x/exp/higherorder/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-9-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/exp/maps@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:f077b1339d3126daea0618185bcbb63b9884d7c754263944a8e6161207151900
Source10:        https://proxy.golang.org/github.com/charmbracelet/x/exp/maps/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-10-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/exp/open@v0.1.2-0.20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:a01fbc1a2b0109dccca304e63ada0e114c66a609d24f95a2887eabd1dc1690df
Source11:        https://proxy.golang.org/github.com/charmbracelet/x/exp/open/@v/v0.1.2-0.20261118134922-ee8f5034ce23.zip#/module-11-v0.1.2-0.20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/exp/ordered@v0.1.1-0.20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:c38acdf328cb8ade8ba425cbf5b7157aeb6a5397584cdf530154052f8fff249c
Source12:        https://proxy.golang.org/github.com/charmbracelet/x/exp/ordered/@v/v0.1.1-0.20261118134922-ee8f5034ce23.zip#/module-12-v0.1.1-0.20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/exp/slice@v0.1.0
#!RemoteAsset:  sha256:880715c12d1ccef16c553be450abde74fc73e912ce1fa63614009ad487316039
Source13:        https://proxy.golang.org/github.com/charmbracelet/x/exp/slice/@v/v0.1.0.zip#/module-13-v0.1.0.zip
# Module: github.com/charmbracelet/x/exp/strings@v0.1.0
#!RemoteAsset:  sha256:cc0026b059aeba820a8c13b3a1acc74727e9783f1994eac7127536703e7c66f6
Source14:        https://proxy.golang.org/github.com/charmbracelet/x/exp/strings/@v/v0.1.0.zip#/module-14-v0.1.0.zip
# Module: github.com/charmbracelet/x/exp/teatest@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:10fa36264e3068199f8ec18b311259fffd637b72c0822a23a4262072058bb1ad
Source15:        https://proxy.golang.org/github.com/charmbracelet/x/exp/teatest/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-15-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/exp/teatest/v2@v2.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:ca78a88966c39a92d89189716b3347cdad9a78352c9f4b4acfb33ba2e919303a
Source16:        https://proxy.golang.org/github.com/charmbracelet/x/exp/teatest/v2/@v/v2.0.0-20261118134922-ee8f5034ce23.zip#/module-16-v2.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/exp/toner@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:d66ed0a06cab5c2521834a555a9d3c7fc216e12f2fd6a619c3717c7bb8118d6a
Source17:        https://proxy.golang.org/github.com/charmbracelet/x/exp/toner/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-17-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/gitignore@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:519cae85674b33df7be75f474069b80b252f1043b08f8b0c7181e5d5642a504a
Source18:        https://proxy.golang.org/github.com/charmbracelet/x/gitignore/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-18-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/input@v0.3.8-0.20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:91d0dfe1d80b5ba6f5ff0672f19d3ce2729d33ee14000b3a274806d708eea034
Source19:        https://proxy.golang.org/github.com/charmbracelet/x/input/@v/v0.3.8-0.20261118134922-ee8f5034ce23.zip#/module-19-v0.3.8-0.20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/json@v0.2.0
#!RemoteAsset:  sha256:bb4ac2526104245555f69c7b53294618d90ca9781ffbfa347d35513292ddd944
Source20:        https://proxy.golang.org/github.com/charmbracelet/x/json/@v/v0.2.0.zip#/module-20-v0.2.0.zip
# Module: github.com/charmbracelet/x/mosaic@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:511d5460998dfc4b0aff78289d5ad6a1509ee9574469d33b2cb2ccae7b279e38
Source21:        https://proxy.golang.org/github.com/charmbracelet/x/mosaic/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-21-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/pony@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:f20d0b774a221409d0ea2bf8b86b34e7ee96285823f74c17d0b859eec3ed8d53
Source22:        https://proxy.golang.org/github.com/charmbracelet/x/pony/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-22-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/powernap@v0.1.7
#!RemoteAsset:  sha256:b332f69192adef239ef6dd0f536026f547728b9e988f2598f44fe2f80f0d547c
Source23:        https://proxy.golang.org/github.com/charmbracelet/x/powernap/@v/v0.1.7.zip#/module-23-v0.1.7.zip
# Module: github.com/charmbracelet/x/sshkey@v0.2.2-0.20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:517f5a076b77147a1938f7828019f1cc6372a5263d066c92f60ed2969ba72d5f
Source24:        https://proxy.golang.org/github.com/charmbracelet/x/sshkey/@v/v0.2.2-0.20261118134922-ee8f5034ce23.zip#/module-24-v0.2.2-0.20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/term@v0.2.2
#!RemoteAsset:  sha256:0452a430f7e6882393f81ba19a70a63709960acb9743e1199a7b04d908e6b506
Source25:        https://proxy.golang.org/github.com/charmbracelet/x/term/@v/v0.2.2.zip#/module-25-v0.2.2.zip
# Module: github.com/charmbracelet/x/termios@v0.1.2-0.20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:96e1b709fd3ae16bd0dca16b3ee9425ceea86d9b2f2ff1b0c512dfd531d67b8f
Source26:        https://proxy.golang.org/github.com/charmbracelet/x/termios/@v/v0.1.2-0.20261118134922-ee8f5034ce23.zip#/module-26-v0.1.2-0.20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/vt@v0.1.1
#!RemoteAsset:  sha256:83dcf273582b3257ca242d615af977474981cb7a7e289d49e64a5fd0d336d89a
Source27:        https://proxy.golang.org/github.com/charmbracelet/x/vt/@v/v0.1.1.zip#/module-27-v0.1.1.zip
# Module: github.com/charmbracelet/x/vttest@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:37a287217ab126283bcbb6fe03010500202950f555de3dcbec5528603f1bbd97
Source28:        https://proxy.golang.org/github.com/charmbracelet/x/vttest/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-28-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/wcwidth@v0.0.0-20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:1a375e11f32ca7bbb51a722beebf079fb524a83f463cec3488a627318b314346
Source29:        https://proxy.golang.org/github.com/charmbracelet/x/wcwidth/@v/v0.0.0-20261118134922-ee8f5034ce23.zip#/module-29-v0.0.0-20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/windows@v0.2.3-0.20261118134922-ee8f5034ce23
#!RemoteAsset:  sha256:5fa55b1a7281c62fe59e06cc5f16567a5420c5b3a0032842cf6662cf8abd5899
Source30:        https://proxy.golang.org/github.com/charmbracelet/x/windows/@v/v0.2.3-0.20261118134922-ee8f5034ce23.zip#/module-30-v0.2.3-0.20261118134922-ee8f5034ce23.zip
# Module: github.com/charmbracelet/x/xpty@v0.1.4
#!RemoteAsset:  sha256:47236f2cbc5c48e745e3640d3cf9ae073752c79c147f059c4f95ec622873ab60
Source31:        https://proxy.golang.org/github.com/charmbracelet/x/xpty/@v/v0.1.4.zip#/module-31-v0.1.4.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.5
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(charm.land/bubbletea/v2)
BuildRequires:  go(github.com/aymanbagabas/go-udiff)
BuildRequires:  go(github.com/bits-and-blooms/bitset)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/charmbracelet/ultraviolet)
BuildRequires:  go(github.com/charmbracelet/ultraviolet/screen)
BuildRequires:  go(github.com/clipperhouse/displaywidth)
BuildRequires:  go(github.com/clipperhouse/uax29/v2/graphemes)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/golang/freetype)
BuildRequires:  go(github.com/golang/freetype/truetype)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/mitchellh/mapstructure)
BuildRequires:  go(github.com/muesli/cancelreader)
BuildRequires:  go(github.com/rivo/uniseg)
BuildRequires:  go(github.com/sourcegraph/jsonrpc2)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/xo/terminfo)
BuildRequires:  go(golang.org/x/crypto/ssh)
BuildRequires:  go(golang.org/x/image/draw)
BuildRequires:  go(golang.org/x/image/font)
BuildRequires:  go(golang.org/x/image/font/gofont/gomono)
BuildRequires:  go(golang.org/x/image/font/gofont/gomonobold)
BuildRequires:  go(golang.org/x/image/font/gofont/gomonobolditalic)
BuildRequires:  go(golang.org/x/image/font/gofont/gomonoitalic)
BuildRequires:  go(golang.org/x/image/math/fixed)
BuildRequires:  go(golang.org/x/sys/unix)
BuildRequires:  go(golang.org/x/text/cases)
BuildRequires:  go(golang.org/x/text/language)

# The repository root is not a module, but other packages require this path.
Provides:       go(github.com/charmbracelet/x) = %{version}

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/charmbracelet/x/powernap) = 0.1.7

Requires:       go(charm.land/bubbletea/v2)
Requires:       go(github.com/aymanbagabas/go-udiff)
Requires:       go(github.com/bits-and-blooms/bitset)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/charmbracelet/ultraviolet)
Requires:       go(github.com/charmbracelet/ultraviolet/screen)
Requires:       go(github.com/clipperhouse/displaywidth)
Requires:       go(github.com/clipperhouse/uax29/v2/graphemes)
Requires:       go(github.com/creack/pty)
Requires:       go(github.com/golang/freetype)
Requires:       go(github.com/golang/freetype/truetype)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/mitchellh/mapstructure)
Requires:       go(github.com/muesli/cancelreader)
Requires:       go(github.com/rivo/uniseg)
Requires:       go(github.com/sourcegraph/jsonrpc2)
Requires:       go(github.com/stretchr/testify/assert)
Requires:       go(github.com/stretchr/testify/require)
Requires:       go(github.com/xo/terminfo)
Requires:       go(golang.org/x/crypto/ssh)
Requires:       go(golang.org/x/image/draw)
Requires:       go(golang.org/x/image/font)
Requires:       go(golang.org/x/image/font/gofont/gomono)
Requires:       go(golang.org/x/image/font/gofont/gomonobold)
Requires:       go(golang.org/x/image/font/gofont/gomonobolditalic)
Requires:       go(golang.org/x/image/font/gofont/gomonoitalic)
Requires:       go(golang.org/x/image/math/fixed)
Requires:       go(golang.org/x/sys/unix)
Requires:       go(golang.org/x/text/cases)
Requires:       go(golang.org/x/text/language)

# Not packaged, only needed by packages whose tests are skipped in %%check:
#   github.com/charmbracelet/huh

%description
This repository contains experimental Charmbracelet Go packages covering ANSI
sequence handling, terminal cell buffers, terminal input, PTY abstractions, and
related terminal UI building blocks.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/charmbracelet/x/ansi"
cp -a "module-0/github.com/charmbracelet/x/ansi@v0.11.10/." "gopath/src/github.com/charmbracelet/x/ansi/"
install -D -p -m 0644 "module-0/github.com/charmbracelet/x/ansi@v0.11.10/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/charmbracelet/x/cellbuf"
cp -a "module-1/github.com/charmbracelet/x/cellbuf@v0.0.16-0.20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/cellbuf/"
install -D -p -m 0644 "module-1/github.com/charmbracelet/x/cellbuf@v0.0.16-0.20261118134922-ee8f5034ce23/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/charmbracelet/x/colors"
cp -a "module-2/github.com/charmbracelet/x/colors@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/colors/"
install -D -p -m 0644 "module-2/github.com/charmbracelet/x/colors@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/github.com/charmbracelet/x/conpty"
cp -a "module-3/github.com/charmbracelet/x/conpty@v0.2.0/." "gopath/src/github.com/charmbracelet/x/conpty/"
install -D -p -m 0644 "module-3/github.com/charmbracelet/x/conpty@v0.2.0/LICENSE" "licenses/module-3/LICENSE"

unzip -q "%{SOURCE4}" -d module-4
mkdir -p "gopath/src/github.com/charmbracelet/x/editor"
cp -a "module-4/github.com/charmbracelet/x/editor@v0.2.0/." "gopath/src/github.com/charmbracelet/x/editor/"
install -D -p -m 0644 "module-4/github.com/charmbracelet/x/editor@v0.2.0/LICENSE" "licenses/module-4/LICENSE"

unzip -q "%{SOURCE5}" -d module-5
mkdir -p "gopath/src/github.com/charmbracelet/x/errors"
cp -a "module-5/github.com/charmbracelet/x/errors@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/errors/"
install -D -p -m 0644 "module-5/github.com/charmbracelet/x/errors@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-5/LICENSE"

unzip -q "%{SOURCE6}" -d module-6
mkdir -p "gopath/src/github.com/charmbracelet/x/etag"
cp -a "module-6/github.com/charmbracelet/x/etag@v0.2.0/." "gopath/src/github.com/charmbracelet/x/etag/"
install -D -p -m 0644 "module-6/github.com/charmbracelet/x/etag@v0.2.0/LICENSE" "licenses/module-6/LICENSE"

unzip -q "%{SOURCE7}" -d module-7
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/charmtone"
cp -a "module-7/github.com/charmbracelet/x/exp/charmtone@v0.1.1/." "gopath/src/github.com/charmbracelet/x/exp/charmtone/"
install -D -p -m 0644 "module-7/github.com/charmbracelet/x/exp/charmtone@v0.1.1/LICENSE" "licenses/module-7/LICENSE"

unzip -q "%{SOURCE8}" -d module-8
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/golden"
cp -a "module-8/github.com/charmbracelet/x/exp/golden@v0.1.0/." "gopath/src/github.com/charmbracelet/x/exp/golden/"
install -D -p -m 0644 "module-8/github.com/charmbracelet/x/exp/golden@v0.1.0/LICENSE" "licenses/module-8/LICENSE"

unzip -q "%{SOURCE9}" -d module-9
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/higherorder"
cp -a "module-9/github.com/charmbracelet/x/exp/higherorder@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/exp/higherorder/"
install -D -p -m 0644 "module-9/github.com/charmbracelet/x/exp/higherorder@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-9/LICENSE"

unzip -q "%{SOURCE10}" -d module-10
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/maps"
cp -a "module-10/github.com/charmbracelet/x/exp/maps@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/exp/maps/"
install -D -p -m 0644 "module-10/github.com/charmbracelet/x/exp/maps@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-10/LICENSE"

unzip -q "%{SOURCE11}" -d module-11
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/open"
cp -a "module-11/github.com/charmbracelet/x/exp/open@v0.1.2-0.20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/exp/open/"
install -D -p -m 0644 "module-11/github.com/charmbracelet/x/exp/open@v0.1.2-0.20261118134922-ee8f5034ce23/LICENSE" "licenses/module-11/LICENSE"

unzip -q "%{SOURCE12}" -d module-12
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/ordered"
cp -a "module-12/github.com/charmbracelet/x/exp/ordered@v0.1.1-0.20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/exp/ordered/"
install -D -p -m 0644 "module-12/github.com/charmbracelet/x/exp/ordered@v0.1.1-0.20261118134922-ee8f5034ce23/LICENSE" "licenses/module-12/LICENSE"

unzip -q "%{SOURCE13}" -d module-13
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/slice"
cp -a "module-13/github.com/charmbracelet/x/exp/slice@v0.1.0/." "gopath/src/github.com/charmbracelet/x/exp/slice/"
install -D -p -m 0644 "module-13/github.com/charmbracelet/x/exp/slice@v0.1.0/LICENSE" "licenses/module-13/LICENSE"

unzip -q "%{SOURCE14}" -d module-14
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/strings"
cp -a "module-14/github.com/charmbracelet/x/exp/strings@v0.1.0/." "gopath/src/github.com/charmbracelet/x/exp/strings/"
install -D -p -m 0644 "module-14/github.com/charmbracelet/x/exp/strings@v0.1.0/LICENSE" "licenses/module-14/LICENSE"

unzip -q "%{SOURCE15}" -d module-15
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/teatest"
cp -a "module-15/github.com/charmbracelet/x/exp/teatest@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/exp/teatest/"
install -D -p -m 0644 "module-15/github.com/charmbracelet/x/exp/teatest@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-15/LICENSE"

unzip -q "%{SOURCE16}" -d module-16
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/teatest/v2"
cp -a "module-16/github.com/charmbracelet/x/exp/teatest/v2@v2.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/exp/teatest/v2/"
install -D -p -m 0644 "module-16/github.com/charmbracelet/x/exp/teatest/v2@v2.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-16/LICENSE"

unzip -q "%{SOURCE17}" -d module-17
mkdir -p "gopath/src/github.com/charmbracelet/x/exp/toner"
cp -a "module-17/github.com/charmbracelet/x/exp/toner@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/exp/toner/"
install -D -p -m 0644 "module-17/github.com/charmbracelet/x/exp/toner@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-17/LICENSE"

unzip -q "%{SOURCE18}" -d module-18
mkdir -p "gopath/src/github.com/charmbracelet/x/gitignore"
cp -a "module-18/github.com/charmbracelet/x/gitignore@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/gitignore/"
install -D -p -m 0644 "module-18/github.com/charmbracelet/x/gitignore@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-18/LICENSE"

unzip -q "%{SOURCE19}" -d module-19
mkdir -p "gopath/src/github.com/charmbracelet/x/input"
cp -a "module-19/github.com/charmbracelet/x/input@v0.3.8-0.20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/input/"
install -D -p -m 0644 "module-19/github.com/charmbracelet/x/input@v0.3.8-0.20261118134922-ee8f5034ce23/LICENSE" "licenses/module-19/LICENSE"

unzip -q "%{SOURCE20}" -d module-20
mkdir -p "gopath/src/github.com/charmbracelet/x/json"
cp -a "module-20/github.com/charmbracelet/x/json@v0.2.0/." "gopath/src/github.com/charmbracelet/x/json/"
install -D -p -m 0644 "module-20/github.com/charmbracelet/x/json@v0.2.0/LICENSE" "licenses/module-20/LICENSE"

unzip -q "%{SOURCE21}" -d module-21
mkdir -p "gopath/src/github.com/charmbracelet/x/mosaic"
cp -a "module-21/github.com/charmbracelet/x/mosaic@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/mosaic/"
install -D -p -m 0644 "module-21/github.com/charmbracelet/x/mosaic@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-21/LICENSE"

unzip -q "%{SOURCE22}" -d module-22
mkdir -p "gopath/src/github.com/charmbracelet/x/pony"
cp -a "module-22/github.com/charmbracelet/x/pony@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/pony/"
install -D -p -m 0644 "module-22/github.com/charmbracelet/x/pony@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-22/LICENSE"

unzip -q "%{SOURCE23}" -d module-23
mkdir -p "gopath/src/github.com/charmbracelet/x/powernap"
cp -a "module-23/github.com/charmbracelet/x/powernap@v0.1.7/." "gopath/src/github.com/charmbracelet/x/powernap/"
install -D -p -m 0644 "module-23/github.com/charmbracelet/x/powernap@v0.1.7/LICENSE" "licenses/module-23/LICENSE"
install -D -p -m 0644 "module-23/github.com/charmbracelet/x/powernap@v0.1.7/pkg/lsp/protocol/LICENSE" "licenses/module-23/pkg/lsp/protocol/LICENSE"

unzip -q "%{SOURCE24}" -d module-24
mkdir -p "gopath/src/github.com/charmbracelet/x/sshkey"
cp -a "module-24/github.com/charmbracelet/x/sshkey@v0.2.2-0.20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/sshkey/"
install -D -p -m 0644 "module-24/github.com/charmbracelet/x/sshkey@v0.2.2-0.20261118134922-ee8f5034ce23/LICENSE" "licenses/module-24/LICENSE"

unzip -q "%{SOURCE25}" -d module-25
mkdir -p "gopath/src/github.com/charmbracelet/x/term"
cp -a "module-25/github.com/charmbracelet/x/term@v0.2.2/." "gopath/src/github.com/charmbracelet/x/term/"
install -D -p -m 0644 "module-25/github.com/charmbracelet/x/term@v0.2.2/LICENSE" "licenses/module-25/LICENSE"

unzip -q "%{SOURCE26}" -d module-26
mkdir -p "gopath/src/github.com/charmbracelet/x/termios"
cp -a "module-26/github.com/charmbracelet/x/termios@v0.1.2-0.20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/termios/"
install -D -p -m 0644 "module-26/github.com/charmbracelet/x/termios@v0.1.2-0.20261118134922-ee8f5034ce23/LICENSE" "licenses/module-26/LICENSE"

unzip -q "%{SOURCE27}" -d module-27
mkdir -p "gopath/src/github.com/charmbracelet/x/vt"
cp -a "module-27/github.com/charmbracelet/x/vt@v0.1.1/." "gopath/src/github.com/charmbracelet/x/vt/"
install -D -p -m 0644 "module-27/github.com/charmbracelet/x/vt@v0.1.1/LICENSE" "licenses/module-27/LICENSE"

unzip -q "%{SOURCE28}" -d module-28
mkdir -p "gopath/src/github.com/charmbracelet/x/vttest"
cp -a "module-28/github.com/charmbracelet/x/vttest@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/vttest/"
install -D -p -m 0644 "module-28/github.com/charmbracelet/x/vttest@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-28/LICENSE"

unzip -q "%{SOURCE29}" -d module-29
mkdir -p "gopath/src/github.com/charmbracelet/x/wcwidth"
cp -a "module-29/github.com/charmbracelet/x/wcwidth@v0.0.0-20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/wcwidth/"
install -D -p -m 0644 "module-29/github.com/charmbracelet/x/wcwidth@v0.0.0-20261118134922-ee8f5034ce23/LICENSE" "licenses/module-29/LICENSE"

unzip -q "%{SOURCE30}" -d module-30
mkdir -p "gopath/src/github.com/charmbracelet/x/windows"
cp -a "module-30/github.com/charmbracelet/x/windows@v0.2.3-0.20261118134922-ee8f5034ce23/." "gopath/src/github.com/charmbracelet/x/windows/"
install -D -p -m 0644 "module-30/github.com/charmbracelet/x/windows@v0.2.3-0.20261118134922-ee8f5034ce23/LICENSE" "licenses/module-30/LICENSE"

unzip -q "%{SOURCE31}" -d module-31
mkdir -p "gopath/src/github.com/charmbracelet/x/xpty"
cp -a "module-31/github.com/charmbracelet/x/xpty@v0.1.4/." "gopath/src/github.com/charmbracelet/x/xpty/"
install -D -p -m 0644 "module-31/github.com/charmbracelet/x/xpty@v0.1.4/LICENSE" "licenses/module-31/LICENSE"

pushd "gopath/src/github.com/charmbracelet/x"
# Align input test expectation with in-tree ansi/kitty (Quite -> Quiet field fix).
sed -i 's/kitty\.Options{ID: 1337, Quite: 1}/kitty.Options{ID: 1337, Quiet: 1}/' input/key_test.go
popd

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
# Exclude only subtrees with upward dependency cycles on higher-level Charm
# modules (lipgloss, bubbletea, huh, ultraviolet, fang).
# Skip mosaic/TestRender (GitHub archive stores fixtures/charm-wish.png as a Git LFS pointer)
# and powernap/TestLoadDefaults/clangd (upstream configs.json added c.doxygen/cpp.doxygen).
%{__go} test %{go_test_flags_default} -skip '^TestRender$|^TestLoadDefaults$/^clangd$' $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/charmbracelet/x/colors|github\.com/charmbracelet/x/examples.*|github\.com/charmbracelet/x/exp/teatest.*|github\.com/charmbracelet/x/pony.*|github\.com/charmbracelet/x/sshkey|github\.com/charmbracelet/x/vt.*|github\.com/charmbracelet/x/sshkey')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
