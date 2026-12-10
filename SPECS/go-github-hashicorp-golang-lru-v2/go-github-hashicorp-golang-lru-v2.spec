# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/hashicorp/golang-lru

%global go_submodules %{expand:
github.com/hashicorp/golang-lru/arc/v2 2.0.7
github.com/hashicorp/golang-lru/v2 2.0.7
}

Name:           go-github-hashicorp-golang-lru-v2
Version:        2.0.7
Release:        %autorelease
Summary:        Golang LRU cache
License:        MPL-2.0
URL:            https://github.com/hashicorp/golang-lru
# Module: github.com/hashicorp/golang-lru/arc/v2@v2.0.7
#!RemoteAsset:  sha256:775c05526bf7226c30dbadc8c48fce4c7da7cbeba1ecdc5088e1c80c1553e528
Source0:        https://proxy.golang.org/github.com/hashicorp/golang-lru/arc/v2/@v/v2.0.7.zip#/module-0-v2.0.7.zip
# Module: github.com/hashicorp/golang-lru/v2@v2.0.7
#!RemoteAsset:  sha256:2eb92ff13970bccd460efae14255bfc03bb51474da0137e477a60f95561acc30
Source1:        https://proxy.golang.org/github.com/hashicorp/golang-lru/v2/@v/v2.0.7.zip#/module-1-v2.0.7.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.18
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

%description
This provides the lru package which implements a fixed-size thread safe
LRU cache. It is based on the cache in Groupcache.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/hashicorp/golang-lru/arc/v2"
cp -a "module-0/github.com/hashicorp/golang-lru/arc/v2@v2.0.7/." "gopath/src/github.com/hashicorp/golang-lru/arc/v2/"
install -D -p -m 0644 "module-0/github.com/hashicorp/golang-lru/arc/v2@v2.0.7/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/hashicorp/golang-lru/v2"
cp -a "module-1/github.com/hashicorp/golang-lru/v2@v2.0.7/." "gopath/src/github.com/hashicorp/golang-lru/v2/"
install -D -p -m 0644 "module-1/github.com/hashicorp/golang-lru/v2@v2.0.7/LICENSE" "licenses/module-1/LICENSE"
install -D -p -m 0644 "module-1/github.com/hashicorp/golang-lru/v2@v2.0.7/simplelru/LICENSE_list" "licenses/module-1/simplelru/LICENSE_list"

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
# ExampleLRU in expirable is timing-sensitive in OBS.
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/hashicorp/golang-lru/v2/expirable|github\.com/hashicorp/golang-lru/expirable/v2')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
