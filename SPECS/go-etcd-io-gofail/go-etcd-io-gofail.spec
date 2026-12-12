# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  go.etcd.io/gofail

%global go_submodules %{expand:
go.etcd.io/gofail 0.2.0
}

Name:           go-etcd-io-gofail
Version:        0.2.0
Release:        %autorelease
Summary:        failpoints for go
License:        Apache-2.0
URL:            https://github.com/etcd-io/gofail
# Module: go.etcd.io/gofail@v0.2.0
#!RemoteAsset:  sha256:136c5e74ee835b126de670d9e462fa83c48d3ca5fa0f4c51fda10ec6995764ec
Source0:        https://proxy.golang.org/go.etcd.io/gofail/@v/v0.2.0.zip#/module-0-v0.2.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.21
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(go.etcd.io/gofail) = 0.2.0

%description
An implementation of failpoints for golang. Please read design.md for a deeper understanding.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/go.etcd.io/gofail"
cp -a "module-0/go.etcd.io/gofail@v0.2.0/." "gopath/src/go.etcd.io/gofail/"
install -D -p -m 0644 "module-0/go.etcd.io/gofail@v0.2.0/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/go.etcd.io/gofail@v0.2.0/NOTICE" "licenses/module-0/NOTICE"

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
%{__go} test %{go_test_flags_default} "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
