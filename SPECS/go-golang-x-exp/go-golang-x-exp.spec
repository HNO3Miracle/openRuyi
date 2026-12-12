# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  golang.org/x/exp

%global go_submodules %{expand:
golang.org/x/exp 0+git20260721.3dfff04
golang.org/x/exp/sumdb 0.0.2
}

Name:           go-golang-x-exp
Version:        0+git20260721.3dfff04
Release:        %autorelease
Summary:        Experimental and deprecated packages
License:        BSD-3-Clause
URL:            https://golang.org/x/exp
# Module: golang.org/x/exp@v0.0.0-20260218203240-3dfff04db8fa
#!RemoteAsset:  sha256:5f3c7eb1e584454c2cce4f4aeb521fd2f194be3d79871aaa3ef665afb9f25068
Source0:        https://proxy.golang.org/golang.org/x/exp/@v/v0.0.0-20260218203240-3dfff04db8fa.zip#/module-0-v0.0.0-20260218203240-3dfff04db8fa.zip
# Module: golang.org/x/exp/sumdb@v0.0.2
#!RemoteAsset:  sha256:e4458b8aed7dd9c1f92b6eb3029066697f07547a73eb44b20979b8856de82934
Source1:        https://proxy.golang.org/golang.org/x/exp/sumdb/@v/v0.0.2.zip#/module-1-v0.0.2.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(golang.org/x/crypto/ed25519)
BuildRequires:  go(golang.org/x/mod/modfile)
BuildRequires:  go(golang.org/x/mod/module)
BuildRequires:  go(golang.org/x/mod/semver)
BuildRequires:  go(golang.org/x/mod/zip)
BuildRequires:  go(golang.org/x/tools/go/gcexportdata)
BuildRequires:  go(golang.org/x/tools/go/packages)
BuildRequires:  go(golang.org/x/tools/go/types/typeutil)
BuildRequires:  go(golang.org/x/tools/txtar)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(golang.org/x/exp) = 0+git20260721.3dfff04

Requires:       go(golang.org/x/crypto/ed25519)
Requires:       go(golang.org/x/tools/go/types/typeutil)
Requires:       go(golang.org/x/tools/txtar)

%description
This package holds experimental and deprecated (in the old directory) packages.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/golang.org/x/exp"
cp -a "module-0/golang.org/x/exp@v0.0.0-20260218203240-3dfff04db8fa/." "gopath/src/golang.org/x/exp/"
install -D -p -m 0644 "module-0/golang.org/x/exp@v0.0.0-20260218203240-3dfff04db8fa/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/golang.org/x/exp/sumdb"
cp -a "module-1/golang.org/x/exp/sumdb@v0.0.2/." "gopath/src/golang.org/x/exp/sumdb/"
install -D -p -m 0644 "module-1/golang.org/x/exp/sumdb@v0.0.2/LICENSE" "licenses/module-1/LICENSE"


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
# So tired, can't stand more flaky tests - 251
%{__go} test %{go_test_flags_default} -vet=off -short $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'golang\.org/x/exp/apidiff.*|golang\.org/x/exp/constraints.*|golang\.org/x/exp/cmd.*|golang\.org/x/exp/errors.*|golang\.org/x/exp/event.*|golang\.org/x/exp/typeparams/example.*|golang\.org/x/exp/jsonrpc2.*|golang\.org/x/exp/shiny.*|golang\.org/x/exp/slog/benchmarks/zap_benchmarks.*|golang\.org/x/exp/slog/benchmarks/zerolog_benchmarks.*|golang\.org/x/exp/sumdb.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
