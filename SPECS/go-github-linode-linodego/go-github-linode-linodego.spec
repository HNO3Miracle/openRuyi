# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: tangyihong <yihong.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/linode/linodego

%global go_submodules %{expand:
github.com/linode/linodego 1.69.1
github.com/linode/linodego/k8s 1.25.2
}

Name:           go-github-linode-linodego
Version:        1.69.1
Release:        %autorelease
Summary:        Go client for the Linode REST v4 API
License:        MIT
URL:            https://github.com/linode/linodego
# Module: github.com/linode/linodego@v1.69.1
#!RemoteAsset:  sha256:c5d980b70d897ce47cd4897eeb009a2e247ffaec350158aad7e9efbd06ca5efe
Source0:        https://proxy.golang.org/github.com/linode/linodego/@v/v1.69.1.zip#/module-0-v1.69.1.zip
# Module: github.com/linode/linodego/k8s@v1.25.2
#!RemoteAsset:  sha256:e82aaa0d079f8e70e49d438d0c075026eebb8339f0dc0d30fb98bdfa0e2a867a
Source1:        https://proxy.golang.org/github.com/linode/linodego/k8s/@v/v1.25.2.zip#/module-1-v1.25.2.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/go-resty/resty/v2)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-querystring/query)
BuildRequires:  go(github.com/jarcoal/httpmock)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/net/http2)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/text/cases)
BuildRequires:  go(golang.org/x/text/language)
BuildRequires:  go(gopkg.in/ini.v1)
BuildRequires:  go(k8s.io/api/core/v1)
BuildRequires:  go(k8s.io/apimachinery/pkg/apis/meta/v1)
BuildRequires:  go(k8s.io/client-go/kubernetes)
BuildRequires:  go(k8s.io/client-go/tools/clientcmd)
BuildRequires:  go(k8s.io/client-go/transport)
Requires:       go(github.com/go-resty/resty/v2)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(github.com/google/go-querystring/query)
Requires:       go(github.com/jarcoal/httpmock)
Requires:       go(golang.org/x/net/http2)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/text/cases)
Requires:       go(golang.org/x/text/language)
Requires:       go(gopkg.in/ini.v1)
Requires:       go(k8s.io/api/core/v1)
Requires:       go(k8s.io/apimachinery/pkg/apis/meta/v1)
Requires:       go(k8s.io/client-go/kubernetes)
Requires:       go(k8s.io/client-go/tools/clientcmd)
Requires:       go(k8s.io/client-go/transport)

%description
Linodego is the Go client library for the Linode REST v4 API. It provides
typed APIs for working with Linode cloud resources from Go programs.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/linode/linodego"
cp -a "module-0/github.com/linode/linodego@v1.69.1/." "gopath/src/github.com/linode/linodego/"
install -D -p -m 0644 "module-0/github.com/linode/linodego@v1.69.1/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/linode/linodego/k8s"
cp -a "module-1/github.com/linode/linodego/k8s@v1.25.2/." "gopath/src/github.com/linode/linodego/k8s/"
install -D -p -m 0644 "module-1/github.com/linode/linodego/k8s@v1.25.2/LICENSE" "licenses/module-1/LICENSE"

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
# Upstream integration tests require a real LINODE_TOKEN cloud credential.
# Go 1.27 vet rejects two upstream error-wrapping test cases; tests still run.
%{__go} test %{go_test_flags_default} -vet=off $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/linode/linodego/test/integration.*|github\.com/linode/linodego/test/unit.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
