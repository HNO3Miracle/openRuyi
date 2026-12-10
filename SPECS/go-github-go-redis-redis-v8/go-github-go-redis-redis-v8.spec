# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/go-redis/redis

%global go_submodules %{expand:
github.com/go-redis/redis/extra/rediscensus/v8 8.11.5
github.com/go-redis/redis/extra/rediscmd/v8 8.11.5
github.com/go-redis/redis/extra/redisotel/v8 8.11.5
github.com/go-redis/redis/v8 8.11.5
}

Name:           go-github-go-redis-redis-v8
Version:        8.11.5
Release:        %autorelease
Summary:        Redis client for Go
License:        BSD-2-Clause
URL:            https://github.com/go-redis/redis
# Module: github.com/go-redis/redis/extra/rediscensus/v8@v8.11.5
#!RemoteAsset:  sha256:1f5297e7cee8918bbefd35a93757cbc79d27bf1e8417b56d6bec23600f58e5a0
Source0:        https://proxy.golang.org/github.com/go-redis/redis/extra/rediscensus/v8/@v/v8.11.5.zip#/module-0-v8.11.5.zip
# Module: github.com/go-redis/redis/extra/rediscmd/v8@v8.11.5
#!RemoteAsset:  sha256:e665a1581e3335d1680624e3d5a27ba8dd0398aac7e62345e7b9e2d76bd0415b
Source1:        https://proxy.golang.org/github.com/go-redis/redis/extra/rediscmd/v8/@v/v8.11.5.zip#/module-1-v8.11.5.zip
# Module: github.com/go-redis/redis/extra/redisotel/v8@v8.11.5
#!RemoteAsset:  sha256:0779a056391340b1f3fed29950f898bca49a9111e4c11dc634ae3025a81f7702
Source2:        https://proxy.golang.org/github.com/go-redis/redis/extra/redisotel/v8/@v/v8.11.5.zip#/module-2-v8.11.5.zip
# Module: github.com/go-redis/redis/v8@v8.11.5
#!RemoteAsset:  sha256:7b373b229f2ed912bd2fa3c91787e9280ff0d40a36e9e5c2783e8db24d44e22c
Source3:        https://proxy.golang.org/github.com/go-redis/redis/v8/@v/v8.11.5.zip#/module-3-v8.11.5.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.17
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/dgryski/go-rendezvous)
BuildRequires:  go(github.com/onsi/ginkgo)
BuildRequires:  go(github.com/onsi/ginkgo/extensions/table)
BuildRequires:  go(github.com/onsi/gomega)
BuildRequires:  go(go.opencensus.io/trace)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.7.0)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/dgryski/go-rendezvous)
Requires:       go(go.opencensus.io/trace)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.7.0)
Requires:       go(go.opentelemetry.io/otel/trace)

%description
Go-redis is a Redis client library for Go with support for standalone servers,
Sentinel, clusters, pipelines, transactions, scripting, and Pub/Sub.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/go-redis/redis/extra/rediscensus/v8"
cp -a "module-0/github.com/go-redis/redis/extra/rediscensus/v8@v8.11.5/." "gopath/src/github.com/go-redis/redis/extra/rediscensus/v8/"
install -D -p -m 0644 "module-0/github.com/go-redis/redis/extra/rediscensus/v8@v8.11.5/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/go-redis/redis/extra/rediscmd/v8"
cp -a "module-1/github.com/go-redis/redis/extra/rediscmd/v8@v8.11.5/." "gopath/src/github.com/go-redis/redis/extra/rediscmd/v8/"
install -D -p -m 0644 "module-1/github.com/go-redis/redis/extra/rediscmd/v8@v8.11.5/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/go-redis/redis/extra/redisotel/v8"
cp -a "module-2/github.com/go-redis/redis/extra/redisotel/v8@v8.11.5/." "gopath/src/github.com/go-redis/redis/extra/redisotel/v8/"
install -D -p -m 0644 "module-2/github.com/go-redis/redis/extra/redisotel/v8@v8.11.5/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/github.com/go-redis/redis/v8"
cp -a "module-3/github.com/go-redis/redis/v8@v8.11.5/." "gopath/src/github.com/go-redis/redis/v8/"
install -D -p -m 0644 "module-3/github.com/go-redis/redis/v8@v8.11.5/LICENSE" "licenses/module-3/LICENSE"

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
# Skip optional OpenTelemetry example: missing go.opentelemetry.io/otel.
# Skip scan-struct example: missing github.com/davecgh/go-spew/spew.
# Skip optional tracing integrations: missing go.opencensus.io/trace and
# go.opentelemetry.io/otel.
# Skip integration suite: dial tcp :6379: connect: connection refused.
# Go 1.26 vet rejects upstream mismatched format strings.
%{__go} test %{go_test_flags_default} -vet=off $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/go-redis/redis/v8|github\.com/go-redis/redis/v8/example/otel|github\.com/go-redis/redis/v8/example/scan-struct|github\.com/go-redis/redis/v8/extra/rediscensus|github\.com/go-redis/redis/v8/extra/redisotel|github\.com/go-redis/redis/example/otel/v8|github\.com/go-redis/redis/example/scan-struct/v8|github\.com/go-redis/redis/extra/rediscensus/v8|github\.com/go-redis/redis/extra/redisotel/v8')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
