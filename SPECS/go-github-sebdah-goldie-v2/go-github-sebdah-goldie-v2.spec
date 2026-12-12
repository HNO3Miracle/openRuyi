# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/sebdah/goldie

%global go_submodules %{expand:
github.com/sebdah/goldie 1.0.0+git20261213.c0dbdf7
github.com/sebdah/goldie/v2 2.8.0
}

Name:           go-github-sebdah-goldie-v2
Version:        2.8.0
Release:        %autorelease
Summary:        Provides test assertions based on golden files
License:        MIT
URL:            https://github.com/sebdah/goldie
# Module: github.com/sebdah/goldie@v1.0.1-0.20251011164250-c0dbdf79aee7
#!RemoteAsset:  sha256:6673b13d0ee5edffd085692ab4b4e90ea01d06f22395a5fc7cc89b682ba4e0cc
Source0:        https://proxy.golang.org/github.com/sebdah/goldie/@v/v1.0.1-0.20251011164250-c0dbdf79aee7.zip#/module-0-v1.0.1-0.20251011164250-c0dbdf79aee7.zip
# Module: github.com/sebdah/goldie/v2@v2.8.0
#!RemoteAsset:  sha256:ed858bc3f13dabcad2416d3ce1ff749ac971fc2b53d574167eafffe85b4ba05c
Source1:        https://proxy.golang.org/github.com/sebdah/goldie/v2/@v/v2.8.0.zip#/module-1-v2.8.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/pmezard/go-difflib/difflib)
BuildRequires:  go(github.com/sergi/go-diff/diffmatchpatch)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)

Requires:       go(github.com/pmezard/go-difflib/difflib)
Requires:       go(github.com/sergi/go-diff/diffmatchpatch)

%description
Golden test utility for Go

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/sebdah/goldie"
cp -a "module-0/github.com/sebdah/goldie@v1.0.1-0.20251011164250-c0dbdf79aee7/." "gopath/src/github.com/sebdah/goldie/"
install -D -p -m 0644 "module-0/github.com/sebdah/goldie@v1.0.1-0.20251011164250-c0dbdf79aee7/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/sebdah/goldie/v2"
cp -a "module-1/github.com/sebdah/goldie/v2@v2.8.0/." "gopath/src/github.com/sebdah/goldie/v2/"
install -D -p -m 0644 "module-1/github.com/sebdah/goldie/v2@v2.8.0/LICENSE" "licenses/module-1/LICENSE"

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
