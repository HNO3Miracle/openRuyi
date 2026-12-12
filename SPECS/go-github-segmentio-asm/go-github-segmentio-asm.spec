# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/segmentio/asm

%global go_submodules %{expand:
github.com/segmentio/asm 1.2.1
}

Name:           go-github-segmentio-asm
Version:        1.2.1
Release:        %autorelease
Summary:        Go library providing algorithms that use modern CPU features
License:        MIT-0
URL:            https://github.com/segmentio/asm
# Module: github.com/segmentio/asm@v1.2.1
#!RemoteAsset:  sha256:04ee03ed0972329c3c8fa1cd57a30397be37b82f3e2ba2251d56ba9c6fbc1d99
Source0:        https://proxy.golang.org/github.com/segmentio/asm/@v/v1.2.1.zip#/module-0-v1.2.1.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.18
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(golang.org/x/sys/cpu)
BuildRequires:  go(golang.org/x/sys/unix)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(github.com/segmentio/asm) = 1.2.1

Requires:       go(golang.org/x/sys/cpu)
Requires:       go(golang.org/x/sys/unix)

%description
asm provides Go implementations of performance-sensitive algorithms optimized
to use modern CPU features and instruction sets.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/segmentio/asm"
cp -a "module-0/github.com/segmentio/asm@v1.2.1/." "gopath/src/github.com/segmentio/asm/"
install -D -p -m 0644 "module-0/github.com/segmentio/asm@v1.2.1/LICENSE" "licenses/module-0/LICENSE"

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
# build/* packages are generator helpers and fail with the current cpu feature API;
# runtime packages such as base64/keyset are still tested. - HNO3Miracle
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/segmentio/asm/build.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
