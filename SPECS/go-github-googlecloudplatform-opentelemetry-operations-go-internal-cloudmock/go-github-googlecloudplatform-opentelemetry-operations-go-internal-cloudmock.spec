# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock

%global go_submodules %{expand:
github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock 0.62.0
}

Name:           go-github-googlecloudplatform-opentelemetry-operations-go-internal-cloudmock
Version:        0.62.0
Release:        %autorelease
Summary:        Cloud mock helpers for OpenTelemetry Google Cloud tests
License:        Apache-2.0
URL:            https://github.com/GoogleCloudPlatform/opentelemetry-operations-go
# Module: github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock@v0.62.0
#!RemoteAsset:  sha256:595fa6d301060df6af865281f1ea9a0a3525f87b99f03d45263d8ecc380b2d8f
Source0:        https://proxy.golang.org/github.com/!google!cloud!platform/opentelemetry-operations-go/internal/cloudmock/@v/v0.62.0.zip#/module-0-v0.62.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.26.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(cloud.google.com/go/logging/apiv2/loggingpb)
BuildRequires:  go(cloud.google.com/go/monitoring/apiv3/v2/monitoringpb)
BuildRequires:  go(cloud.google.com/go/trace/apiv2/tracepb)
BuildRequires:  go(google.golang.org/genproto/googleapis/api/metric)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf/types/known/emptypb)

Requires:       go(cloud.google.com/go/logging/apiv2/loggingpb)
Requires:       go(cloud.google.com/go/monitoring/apiv3/v2/monitoringpb)
Requires:       go(cloud.google.com/go/trace/apiv2/tracepb)
Requires:       go(google.golang.org/genproto/googleapis/api/metric)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/types/known/emptypb)

%description
This package provides cloud mock helpers for OpenTelemetry Google Cloud tests.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock"
cp -a "module-0/github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock@v0.62.0/." "gopath/src/github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock/"
install -D -p -m 0644 "module-0/github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock@v0.62.0/LICENSE" "licenses/module-0/LICENSE"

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
