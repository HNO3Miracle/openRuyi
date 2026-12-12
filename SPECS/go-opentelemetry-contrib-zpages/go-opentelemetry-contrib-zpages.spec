# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  go.opentelemetry.io/contrib/zpages

%global go_submodules %{expand:
go.opentelemetry.io/contrib/zpages 0.69.0
}

Name:           go-opentelemetry-contrib-zpages
Version:        0.69.0
Release:        %autorelease
Summary:        OpenTelemetry zPages for Go
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-go-contrib
# Module: go.opentelemetry.io/contrib/zpages@v0.69.0
#!RemoteAsset:  sha256:94392f995d39149cc87f43125d63e201f272269499350919dc593b661b8775fb
Source0:        https://proxy.golang.org/go.opentelemetry.io/contrib/zpages/@v/v0.69.0.zip#/module-0-v0.69.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.opentelemetry.io/otel/trace)

Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/sdk/trace)
Requires:       go(go.opentelemetry.io/otel/trace)

%description
Package zpages provides in-process debugging pages for OpenTelemetry Go
tracing, including the tracez page that summarizes running and sampled spans.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/go.opentelemetry.io/contrib/zpages"
cp -a "module-0/go.opentelemetry.io/contrib/zpages@v0.69.0/." "gopath/src/go.opentelemetry.io/contrib/zpages/"
install -D -p -m 0644 "module-0/go.opentelemetry.io/contrib/zpages@v0.69.0/LICENSE" "licenses/module-0/LICENSE"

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
# Go 1.27 vet rejects some test code; keep the tests enabled with vet disabled.
%{__go} test %{go_test_flags_default} -vet=off $(%{__go} list "%{go_import_path}/...")

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
