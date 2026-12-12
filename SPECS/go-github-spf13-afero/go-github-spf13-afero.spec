# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/spf13/afero

%global go_submodules %{expand:
github.com/spf13/afero 1.15.0
github.com/spf13/afero/gcsfs 1.15.0
github.com/spf13/afero/sftpfs 1.15.0
}

Name:           go-github-spf13-afero
Version:        1.15.0
Release:        %autorelease
Summary:        The Universal Filesystem Abstraction for Go
License:        Apache-2.0
URL:            https://github.com/spf13/afero
# Module: github.com/spf13/afero@v1.15.0
#!RemoteAsset:  sha256:d03a0bbce87eeaa1c23f0c0276707bb2d59f46efee875d7d7f1d570201be6e1f
Source0:        https://proxy.golang.org/github.com/spf13/afero/@v/v1.15.0.zip#/module-0-v1.15.0.zip
# Module: github.com/spf13/afero/gcsfs@v1.15.0
#!RemoteAsset:  sha256:346338a79e3244d6d3e60b692972d940b96bbd409aa2832e83aafcacefc17bc7
Source1:        https://proxy.golang.org/github.com/spf13/afero/gcsfs/@v/v1.15.0.zip#/module-1-v1.15.0.zip
# Module: github.com/spf13/afero/sftpfs@v1.15.0
#!RemoteAsset:  sha256:825eadc7fc558645123fe709f3554e5e41bd4b1f00b6b06b5c582df5c66755e0
Source2:        https://proxy.golang.org/github.com/spf13/afero/sftpfs/@v/v1.15.0.zip#/module-2-v1.15.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.23.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(cloud.google.com/go/storage)
BuildRequires:  go(github.com/pkg/sftp)
BuildRequires:  go(golang.org/x/crypto/ssh)
BuildRequires:  go(golang.org/x/oauth2/google)
BuildRequires:  go(golang.org/x/text/runes)
BuildRequires:  go(golang.org/x/text/transform)
BuildRequires:  go(golang.org/x/text/unicode/norm)
BuildRequires:  go(google.golang.org/api/iterator)
BuildRequires:  go(google.golang.org/api/option)
Requires:       go(cloud.google.com/go/storage)
Requires:       go(github.com/pkg/sftp)
Requires:       go(golang.org/x/text/runes)
Requires:       go(golang.org/x/text/transform)
Requires:       go(golang.org/x/text/unicode/norm)
Requires:       go(google.golang.org/api/iterator)
Requires:       go(google.golang.org/api/option)

%description
Afero is a powerful and extensible filesystem abstraction system for Go.
It provides a single, unified API for interacting with diverse
filesystems—including the local disk, memory, archives, and network
storage.

Afero acts as a drop-in replacement for the standard os package,
enabling
you to write modular code that is agnostic to the underlying storage,
dramatically simplifies testing, and allows for sophisticated
architectural patterns through filesystem composition.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/spf13/afero"
cp -a "module-0/github.com/spf13/afero@v1.15.0/." "gopath/src/github.com/spf13/afero/"
install -D -p -m 0644 "module-0/github.com/spf13/afero@v1.15.0/LICENSE.txt" "licenses/module-0/LICENSE.txt"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/spf13/afero/gcsfs"
cp -a "module-1/github.com/spf13/afero/gcsfs@v1.15.0/." "gopath/src/github.com/spf13/afero/gcsfs/"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/spf13/afero/sftpfs"
cp -a "module-2/github.com/spf13/afero/sftpfs@v1.15.0/." "gopath/src/github.com/spf13/afero/sftpfs/"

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
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/spf13/afero/gcsfs.*|github\.com/spf13/afero/sftpfs.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
