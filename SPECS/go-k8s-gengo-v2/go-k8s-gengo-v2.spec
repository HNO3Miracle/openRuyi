# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  k8s.io/gengo

%global go_submodules %{expand:
k8s.io/gengo 0+git20260607.25e2208
k8s.io/gengo/v2 2.0.0~git20261213.25e2208
}

Name:           go-k8s-gengo-v2
Version:        0+git20260607.25e2208
Release:        %autorelease
Summary:        Code generation helpers for Go
License:        Apache-2.0
URL:            https://github.com/kubernetes/gengo
# Module: k8s.io/gengo@v0.0.0-20260408192533-25e2208e0dc3
#!RemoteAsset:  sha256:75194d92e89febca1c350a9ad91ba59f20fac310bce4818e5d5ab16396a22661
Source0:        https://proxy.golang.org/k8s.io/gengo/@v/v0.0.0-20260408192533-25e2208e0dc3.zip#/module-0-v0.0.0-20260408192533-25e2208e0dc3.zip
# Module: k8s.io/gengo/v2@v2.0.0-20260408192533-25e2208e0dc3
#!RemoteAsset:  sha256:8fb0fc3a5725329197757208990331b4befbd7de6d66e38e1d56a5ce35331ebe
Source1:        https://proxy.golang.org/k8s.io/gengo/v2/@v/v2.0.0-20260408192533-25e2208e0dc3.zip#/module-1-v2.0.0-20260408192533-25e2208e0dc3.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.24.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/davecgh/go-spew/spew)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/google/gofuzz)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(golang.org/x/tools/go/packages)
BuildRequires:  go(golang.org/x/tools/imports)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(sigs.k8s.io/yaml)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(k8s.io/gengo) = 0+git20260607.25e2208

Requires:       go(github.com/spf13/pflag)
Requires:       go(golang.org/x/tools/go/packages)
Requires:       go(golang.org/x/tools/imports)
Requires:       go(k8s.io/klog/v2)

%description
This package provides Kubernetes code generation helpers for Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/k8s.io/gengo"
cp -a "module-0/k8s.io/gengo@v0.0.0-20260408192533-25e2208e0dc3/." "gopath/src/k8s.io/gengo/"
install -D -p -m 0644 "module-0/k8s.io/gengo@v0.0.0-20260408192533-25e2208e0dc3/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/k8s.io/gengo/v2"
cp -a "module-1/k8s.io/gengo/v2@v2.0.0-20260408192533-25e2208e0dc3/." "gopath/src/k8s.io/gengo/v2/"
install -D -p -m 0644 "module-1/k8s.io/gengo/v2@v2.0.0-20260408192533-25e2208e0dc3/LICENSE" "licenses/module-1/LICENSE"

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
# The repository contains both k8s.io/gengo and k8s.io/gengo/v2 modules plus
# v1 examples; keep %check scoped to the v2 library packages exported here.
# Generator/parser tests use local testdata imports resolved as absolute
# filesystem paths under OBS GOPATH mode and fail before exercising themselves. - HNO3Miracle
%{__go} test %{go_test_flags_default} k8s.io/gengo/v2 k8s.io/gengo/v2/codetags k8s.io/gengo/v2/namer k8s.io/gengo/v2/types

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
