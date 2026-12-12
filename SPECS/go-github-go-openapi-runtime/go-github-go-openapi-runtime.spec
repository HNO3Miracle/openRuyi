# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/go-openapi/runtime

%global go_submodules %{expand:
github.com/go-openapi/runtime 0.29.4
github.com/go-openapi/runtime/client-middleware/opentracing 0.29.4
}

Name:           go-github-go-openapi-runtime
Version:        0.29.4
Release:        %autorelease
Summary:        Runtime client and server components for go-openapi
License:        Apache-2.0
URL:            https://github.com/go-openapi/runtime
# Module: github.com/go-openapi/runtime@v0.29.4
#!RemoteAsset:  sha256:1db75cee0d74741869d74ef4d2cfd8eda2db9cbc566d44b9b85198e3b90aaeb9
Source0:        https://proxy.golang.org/github.com/go-openapi/runtime/@v/v0.29.4.zip#/module-0-v0.29.4.zip
# Module: github.com/go-openapi/runtime/client-middleware/opentracing@v0.29.4
#!RemoteAsset:  sha256:393671d39880aa9b2f081ea5385460a3bb57ff5ea33bc90d4f386503b48fe3c7
Source1:        https://proxy.golang.org/github.com/go-openapi/runtime/client-middleware/opentracing/@v/v0.29.4.zip#/module-1-v0.29.4.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.25.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/docker/go-units)
BuildRequires:  go(github.com/go-openapi/analysis)
BuildRequires:  go(github.com/go-openapi/errors)
BuildRequires:  go(github.com/go-openapi/loads)
BuildRequires:  go(github.com/go-openapi/loads/fmts)
BuildRequires:  go(github.com/go-openapi/spec)
BuildRequires:  go(github.com/go-openapi/strfmt)
BuildRequires:  go(github.com/go-openapi/swag/conv)
BuildRequires:  go(github.com/go-openapi/swag/fileutils)
BuildRequires:  go(github.com/go-openapi/swag/jsonutils)
BuildRequires:  go(github.com/go-openapi/swag/stringutils)
BuildRequires:  go(github.com/go-openapi/testify/enable/yaml/v2)
BuildRequires:  go(github.com/go-openapi/testify/v2/assert)
BuildRequires:  go(github.com/go-openapi/testify/v2/require)
BuildRequires:  go(github.com/go-openapi/validate)
BuildRequires:  go(github.com/opentracing/opentracing-go)
BuildRequires:  go(github.com/opentracing/opentracing-go/ext)
BuildRequires:  go(github.com/opentracing/opentracing-go/log)
BuildRequires:  go(github.com/opentracing/opentracing-go/mocktracer)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace/tracetest)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.37.0)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/sync/errgroup)

Requires:       go(github.com/docker/go-units)
Requires:       go(github.com/go-openapi/analysis)
Requires:       go(github.com/go-openapi/errors)
Requires:       go(github.com/go-openapi/loads)
Requires:       go(github.com/go-openapi/spec)
Requires:       go(github.com/go-openapi/strfmt)
Requires:       go(github.com/go-openapi/swag/conv)
Requires:       go(github.com/go-openapi/swag/fileutils)
Requires:       go(github.com/go-openapi/swag/jsonutils)
Requires:       go(github.com/go-openapi/swag/stringutils)
Requires:       go(github.com/go-openapi/testify/v2/require)
Requires:       go(github.com/go-openapi/validate)
Requires:       go(github.com/opentracing/opentracing-go)
Requires:       go(github.com/opentracing/opentracing-go/ext)
Requires:       go(github.com/opentracing/opentracing-go/log)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/propagation)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.37.0)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/sync/errgroup)

%description
Runtime provides client, server, middleware, authentication, content
negotiation, serialization, and tracing components for generated go-openapi
code.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/go-openapi/runtime"
cp -a "module-0/github.com/go-openapi/runtime@v0.29.4/." "gopath/src/github.com/go-openapi/runtime/"
install -D -p -m 0644 "module-0/github.com/go-openapi/runtime@v0.29.4/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/go-openapi/runtime@v0.29.4/NOTICE" "licenses/module-0/NOTICE"
install -D -p -m 0644 "module-0/github.com/go-openapi/runtime@v0.29.4/middleware/denco/LICENSE" "licenses/module-0/middleware/denco/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/go-openapi/runtime/client-middleware/opentracing"
cp -a "module-1/github.com/go-openapi/runtime/client-middleware/opentracing@v0.29.4/." "gopath/src/github.com/go-openapi/runtime/client-middleware/opentracing/"
install -D -p -m 0644 "module-1/github.com/go-openapi/runtime/client-middleware/opentracing@v0.29.4/LICENSE" "licenses/module-1/LICENSE"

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
