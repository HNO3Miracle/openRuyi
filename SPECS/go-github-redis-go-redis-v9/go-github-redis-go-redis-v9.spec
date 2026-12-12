# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/redis/go-redis

%global go_submodules %{expand:
github.com/redis/go-redis/extra/rediscensus/v9 9.18.0
github.com/redis/go-redis/extra/rediscmd/v9 9.18.0
github.com/redis/go-redis/extra/redisotel-native/v9 9.18.0
github.com/redis/go-redis/extra/redisotel/v9 9.18.0
github.com/redis/go-redis/extra/redisprometheus/v9 9.18.0
github.com/redis/go-redis/v9 9.18.0
}

Name:           go-github-redis-go-redis-v9
Version:        9.18.0
Release:        %autorelease
Summary:        Implements a Redis client
License:        BSD-2-Clause
URL:            https://github.com/redis/go-redis
# Module: github.com/redis/go-redis/extra/rediscensus/v9@v9.18.0
#!RemoteAsset:  sha256:998a7c81dfb1280cfc70b6a29e3d1cb1cd2f9f67c9992a04d44602a818617e18
Source0:        https://proxy.golang.org/github.com/redis/go-redis/extra/rediscensus/v9/@v/v9.18.0.zip#/module-0-v9.18.0.zip
# Module: github.com/redis/go-redis/extra/rediscmd/v9@v9.18.0
#!RemoteAsset:  sha256:49aa98bd0631759328eeccd54b829a76134f4f7f3134c310759630234889687f
Source1:        https://proxy.golang.org/github.com/redis/go-redis/extra/rediscmd/v9/@v/v9.18.0.zip#/module-1-v9.18.0.zip
# Module: github.com/redis/go-redis/extra/redisotel-native/v9@v9.18.0
#!RemoteAsset:  sha256:e6c9b6e0a35fa1cb4ac79f009bfa872f367134d92a560c9253359d8a49a14f31
Source2:        https://proxy.golang.org/github.com/redis/go-redis/extra/redisotel-native/v9/@v/v9.18.0.zip#/module-2-v9.18.0.zip
# Module: github.com/redis/go-redis/extra/redisotel/v9@v9.18.0
#!RemoteAsset:  sha256:eb48c931b3feeb1539348ba12f59ecdb8d2db60d9e4fd4d5a01dfa8f141a2220
Source3:        https://proxy.golang.org/github.com/redis/go-redis/extra/redisotel/v9/@v/v9.18.0.zip#/module-3-v9.18.0.zip
# Module: github.com/redis/go-redis/extra/redisprometheus/v9@v9.18.0
#!RemoteAsset:  sha256:3e05421a96541353c78da7a151111c7f0cc19dbbab5f930803e5c7edb5dff980
Source4:        https://proxy.golang.org/github.com/redis/go-redis/extra/redisprometheus/v9/@v/v9.18.0.zip#/module-4-v9.18.0.zip
# Module: github.com/redis/go-redis/v9@v9.18.0
#!RemoteAsset:  sha256:de2d37608c513b566bf376385ab588662607c0419756707d9248db902d818b00
Source5:        https://proxy.golang.org/github.com/redis/go-redis/v9/@v/v9.18.0.zip#/module-5-v9.18.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.24.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/bsm/ginkgo/v2)
BuildRequires:  go(github.com/bsm/gomega)
BuildRequires:  go(github.com/cespare/xxhash/v2)
BuildRequires:  go(github.com/dgryski/go-rendezvous)
BuildRequires:  go(github.com/prometheus/client_golang/prometheus)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(go.opencensus.io/trace)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace)
BuildRequires:  go(go.opentelemetry.io/otel/sdk/trace/tracetest)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.24.0)
BuildRequires:  go(go.opentelemetry.io/otel/semconv/v1.7.0)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(go.uber.org/atomic)

Requires:       go(github.com/cespare/xxhash/v2)
Requires:       go(github.com/dgryski/go-rendezvous)
Requires:       go(github.com/prometheus/client_golang/prometheus)
Requires:       go(github.com/zeebo/xxh3)
Requires:       go(go.opencensus.io/trace)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/semconv/v1.24.0)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(go.uber.org/atomic)

%description
go-redis is the official Redis client library for the Go programming
language. It offers a straightforward interface for interacting with
Redis servers.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/redis/go-redis/extra/rediscensus/v9"
cp -a "module-0/github.com/redis/go-redis/extra/rediscensus/v9@v9.18.0/." "gopath/src/github.com/redis/go-redis/extra/rediscensus/v9/"
install -D -p -m 0644 "module-0/github.com/redis/go-redis/extra/rediscensus/v9@v9.18.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/redis/go-redis/extra/rediscmd/v9"
cp -a "module-1/github.com/redis/go-redis/extra/rediscmd/v9@v9.18.0/." "gopath/src/github.com/redis/go-redis/extra/rediscmd/v9/"
install -D -p -m 0644 "module-1/github.com/redis/go-redis/extra/rediscmd/v9@v9.18.0/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/redis/go-redis/extra/redisotel-native/v9"
cp -a "module-2/github.com/redis/go-redis/extra/redisotel-native/v9@v9.18.0/." "gopath/src/github.com/redis/go-redis/extra/redisotel-native/v9/"
install -D -p -m 0644 "module-2/github.com/redis/go-redis/extra/redisotel-native/v9@v9.18.0/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/github.com/redis/go-redis/extra/redisotel/v9"
cp -a "module-3/github.com/redis/go-redis/extra/redisotel/v9@v9.18.0/." "gopath/src/github.com/redis/go-redis/extra/redisotel/v9/"
install -D -p -m 0644 "module-3/github.com/redis/go-redis/extra/redisotel/v9@v9.18.0/LICENSE" "licenses/module-3/LICENSE"

unzip -q "%{SOURCE4}" -d module-4
mkdir -p "gopath/src/github.com/redis/go-redis/extra/redisprometheus/v9"
cp -a "module-4/github.com/redis/go-redis/extra/redisprometheus/v9@v9.18.0/." "gopath/src/github.com/redis/go-redis/extra/redisprometheus/v9/"
install -D -p -m 0644 "module-4/github.com/redis/go-redis/extra/redisprometheus/v9@v9.18.0/LICENSE" "licenses/module-4/LICENSE"

unzip -q "%{SOURCE5}" -d module-5
mkdir -p "gopath/src/github.com/redis/go-redis/v9"
cp -a "module-5/github.com/redis/go-redis/v9@v9.18.0/." "gopath/src/github.com/redis/go-redis/v9/"
install -D -p -m 0644 "module-5/github.com/redis/go-redis/v9@v9.18.0/LICENSE" "licenses/module-5/LICENSE"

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
# The tests need a running Redis server, so only compile them.
# Go 1.27 vet rejects non-constant format strings in maintnotifications.
%{__go} test %{go_test_flags_default} -vet=off -run '^$' "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
