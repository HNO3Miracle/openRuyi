# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/aws/smithy-go

%global go_submodules %{expand:
github.com/aws/smithy-go 1.28.2
github.com/aws/smithy-go/aws-http-auth 1.2.1
github.com/aws/smithy-go/aws-http-auth-schemes 1.0.9
github.com/aws/smithy-go/metrics/smithyotelmetrics 1.0.30
github.com/aws/smithy-go/tracing/smithyoteltracing 1.0.30
}

Name:           go-github-aws-smithy-go
Version:        1.28.2
Release:        %autorelease
Summary:        Smithy code generators for Go (in development)
License:        Apache-2.0
URL:            https://github.com/aws/smithy-go
# Module: github.com/aws/smithy-go@v1.28.2
#!RemoteAsset:  sha256:53b42a5130c244491eb4e48f098948b1148a3862ba6ba16761d67f001b55a9b9
Source0:        https://proxy.golang.org/github.com/aws/smithy-go/@v/v1.28.2.zip#/module-0-v1.28.2.zip
# Module: github.com/aws/smithy-go/aws-http-auth@v1.2.1
#!RemoteAsset:  sha256:d7075cc089b3f8a4be743ea60114a4b9d9cfb0a40d6fb02c73ecebcc5a1a0e82
Source1:        https://proxy.golang.org/github.com/aws/smithy-go/aws-http-auth/@v/v1.2.1.zip#/module-1-v1.2.1.zip
# Module: github.com/aws/smithy-go/aws-http-auth-schemes@v1.0.9
#!RemoteAsset:  sha256:26a3b716e4c3d871e0d723ffe0f78ba6e954b0c412b20afb2669cf4b9b890d58
Source2:        https://proxy.golang.org/github.com/aws/smithy-go/aws-http-auth-schemes/@v/v1.0.9.zip#/module-2-v1.0.9.zip
# Module: github.com/aws/smithy-go/metrics/smithyotelmetrics@v1.0.30
#!RemoteAsset:  sha256:74764cc1481307cabe9125dc05791f3eb124bc8c706aa64e685b20fc683c50ca
Source3:        https://proxy.golang.org/github.com/aws/smithy-go/metrics/smithyotelmetrics/@v/v1.0.30.zip#/module-3-v1.0.30.zip
# Module: github.com/aws/smithy-go/tracing/smithyoteltracing@v1.0.30
#!RemoteAsset:  sha256:6e9dccda2510d6b6f69a5e4785d5d1ef288b328694ab2063c8dc31698fccc1a3
Source4:        https://proxy.golang.org/github.com/aws/smithy-go/tracing/smithyoteltracing/@v/v1.0.30.zip#/module-4-v1.0.30.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.24
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/metric)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/metric)
Requires:       go(go.opentelemetry.io/otel/trace)

%description
Smithy code generators for Go and the accompanying smithy-go runtime.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/aws/smithy-go"
cp -a "module-0/github.com/aws/smithy-go@v1.28.2/." "gopath/src/github.com/aws/smithy-go/"
install -D -p -m 0644 "module-0/github.com/aws/smithy-go@v1.28.2/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/aws/smithy-go@v1.28.2/NOTICE" "licenses/module-0/NOTICE"
install -D -p -m 0644 "module-0/github.com/aws/smithy-go@v1.28.2/internal/sync/singleflight/LICENSE" "licenses/module-0/internal/sync/singleflight/LICENSE"
install -D -p -m 0644 "module-0/github.com/aws/smithy-go@v1.28.2/transport/http/protocol/internal/json/internal/stdlib/LICENSE" "licenses/module-0/transport/http/protocol/internal/json/internal/stdlib/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/aws/smithy-go/aws-http-auth"
cp -a "module-1/github.com/aws/smithy-go/aws-http-auth@v1.2.1/." "gopath/src/github.com/aws/smithy-go/aws-http-auth/"
install -D -p -m 0644 "module-1/github.com/aws/smithy-go/aws-http-auth@v1.2.1/LICENSE" "licenses/module-1/LICENSE"

unzip -q "%{SOURCE2}" -d module-2
mkdir -p "gopath/src/github.com/aws/smithy-go/aws-http-auth-schemes"
cp -a "module-2/github.com/aws/smithy-go/aws-http-auth-schemes@v1.0.9/." "gopath/src/github.com/aws/smithy-go/aws-http-auth-schemes/"
install -D -p -m 0644 "module-2/github.com/aws/smithy-go/aws-http-auth-schemes@v1.0.9/LICENSE" "licenses/module-2/LICENSE"

unzip -q "%{SOURCE3}" -d module-3
mkdir -p "gopath/src/github.com/aws/smithy-go/metrics/smithyotelmetrics"
cp -a "module-3/github.com/aws/smithy-go/metrics/smithyotelmetrics@v1.0.30/." "gopath/src/github.com/aws/smithy-go/metrics/smithyotelmetrics/"
install -D -p -m 0644 "module-3/github.com/aws/smithy-go/metrics/smithyotelmetrics@v1.0.30/LICENSE" "licenses/module-3/LICENSE"

unzip -q "%{SOURCE4}" -d module-4
mkdir -p "gopath/src/github.com/aws/smithy-go/tracing/smithyoteltracing"
cp -a "module-4/github.com/aws/smithy-go/tracing/smithyoteltracing@v1.0.30/." "gopath/src/github.com/aws/smithy-go/tracing/smithyoteltracing/"
install -D -p -m 0644 "module-4/github.com/aws/smithy-go/tracing/smithyoteltracing@v1.0.30/LICENSE" "licenses/module-4/LICENSE"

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
# TODO: Test need too much dependencies, add it later - Julian
%{__go} test %{go_test_flags_default} "%{go_import_path}/..." || :

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
