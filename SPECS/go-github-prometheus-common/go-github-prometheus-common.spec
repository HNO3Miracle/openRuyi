# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/prometheus/common

%global go_submodules %{expand:
github.com/prometheus/common 0.72.0
github.com/prometheus/common/assets 0.2.0
}

Name:           go-github-prometheus-common
Version:        0.72.0
Release:        %autorelease
Summary:        Go libraries shared across Prometheus components and libraries.
License:        Apache-2.0
URL:            https://github.com/prometheus/common
# Module: github.com/prometheus/common@v0.72.0
#!RemoteAsset:  sha256:7ba7a7e373c9c87626224e24526d664972848b24a00f36923b94e2e93a6fe182
Source0:        https://proxy.golang.org/github.com/prometheus/common/@v/v0.72.0.zip#/module-0-v0.72.0.zip
# Module: github.com/prometheus/common/assets@v0.2.0
#!RemoteAsset:  sha256:e8bcf444eb69d4dc41764f84401d57a181d282250e4c97b3c2bb31edc93e984b
Source1:        https://proxy.golang.org/github.com/prometheus/common/assets/@v/v0.2.0.zip#/module-1-v0.2.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.26.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/alecthomas/kingpin/v2)
BuildRequires:  go(github.com/golang-jwt/jwt/v5)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/julienschmidt/httprouter)
BuildRequires:  go(github.com/munnerz/goautoneg)
BuildRequires:  go(github.com/mwitkow/go-conntrack)
BuildRequires:  go(github.com/prometheus/client_model/go)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.yaml.in/yaml/v2)
BuildRequires:  go(golang.org/x/net/http/httpproxy)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/oauth2/clientcredentials)
BuildRequires:  go(google.golang.org/protobuf/encoding/protodelim)
BuildRequires:  go(google.golang.org/protobuf/encoding/prototext)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/types/known/timestamppb)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(github.com/prometheus/common) = 0.72.0

Requires:       go(github.com/alecthomas/kingpin/v2)
Requires:       go(github.com/golang-jwt/jwt/v5)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/julienschmidt/httprouter)
Requires:       go(github.com/munnerz/goautoneg)
Requires:       go(github.com/mwitkow/go-conntrack)
Requires:       go(github.com/prometheus/client_model/go)
Requires:       go(go.yaml.in/yaml/v2)
Requires:       go(golang.org/x/net/http/httpproxy)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/oauth2/clientcredentials)
Requires:       go(google.golang.org/protobuf/encoding/protodelim)
Requires:       go(google.golang.org/protobuf/encoding/prototext)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/types/known/timestamppb)

%description
This repository contains Go libraries that are shared across Prometheus
components and libraries. They are considered internal to Prometheus,
without any stability guarantees for external usage.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/prometheus/common"
cp -a "module-0/github.com/prometheus/common@v0.72.0/." "gopath/src/github.com/prometheus/common/"
install -D -p -m 0644 "module-0/github.com/prometheus/common@v0.72.0/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/prometheus/common@v0.72.0/NOTICE" "licenses/module-0/NOTICE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/prometheus/common/assets"
cp -a "module-1/github.com/prometheus/common/assets@v0.2.0/." "gopath/src/github.com/prometheus/common/assets/"
install -D -p -m 0644 "module-1/github.com/prometheus/common/assets@v0.2.0/LICENSE" "licenses/module-1/LICENSE"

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
# Circular dependency with github.com/prometheus/client_golang
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/prometheus/common/config.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
