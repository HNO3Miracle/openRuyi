# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           zpages
%define go_import_path  go.opentelemetry.io/contrib/zpages

Name:           go-opentelemetry-contrib-zpages
Version:        0.69.0
Release:        %autorelease
Summary:        OpenTelemetry zPages for Go
License:        Apache-2.0
URL:            https://github.com/open-telemetry/opentelemetry-go-contrib
#!RemoteAsset:  sha256:94392f995d39149cc87f43125d63e201f272269499350919dc593b661b8775fb
Source0:        https://proxy.golang.org/go.opentelemetry.io/contrib/zpages/@v/v%{version}.zip#/%{_name}-%{version}.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects some test code; keep the tests enabled with vet disabled.
BuildOption(check):  -vet=off

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros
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
# Go proxy ZIPs store module contents below an import-path@version directory.
%setup -q -c -T
unzip -q %{SOURCE0}
cp -a "%{go_import_path}@v%{version}/." .
rm -rf go.opentelemetry.io

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
