# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  go.etcd.io/etcd

%global go_submodules %{expand:
go.etcd.io/etcd/api/v3 3.5.21
go.etcd.io/etcd/client/pkg/v3 3.5.21
go.etcd.io/etcd/client/v3 3.5.21
}

# These tests load certificates from the repository's tests/fixtures, which no
# module ZIP carries, or check for goroutines leaked by a failing test.
%global go_test_exclude go.etcd.io/etcd/client/v3/yaml go.etcd.io/etcd/client/pkg/v3/testutil

Name:           go-etcd-io-etcd
Version:        3.5.21
Release:        %autorelease
Summary:        etcd v3 API and Go client modules
License:        Apache-2.0
URL:            https://github.com/etcd-io/etcd
# Module: go.etcd.io/etcd/api/v3@v3.5.21
#!RemoteAsset:  sha256:1ec11ba31667e9eb32d396366edd1a63c18c2be4c8a1ede4c2999bac303d36a0
Source0:        https://proxy.golang.org/go.etcd.io/etcd/api/v3/@v/v3.5.21.zip#/module-0-v3.5.21.zip
# Module: go.etcd.io/etcd/client/pkg/v3@v3.5.21
#!RemoteAsset:  sha256:0ebfa39ee015312216e6f71d13d07e978eb63275279350cacdd81697ecbaec7e
Source1:        https://proxy.golang.org/go.etcd.io/etcd/client/pkg/v3/@v/v3.5.21.zip#/module-1-v3.5.21.zip
# Module: go.etcd.io/etcd/client/v3@v3.5.21
#!RemoteAsset:  sha256:1a577fb0b07ffb9f204d7b4ea0a125870c012fc135440ffa04a72d14a44ee878
Source2:        https://proxy.golang.org/go.etcd.io/etcd/client/v3/@v/v3.5.21.zip#/module-2-v3.5.21.zip
BuildArch:      noarch
BuildSystem:    golangmodules
# Go 1.27 vet rejects non-constant status.Errorf formats in retry_interceptor.go.
BuildOption(check):  -vet=off

# https://github.com/etcd-io/etcd/commit/55abfaafbee62a836d8ce178776dca202d5683b4
Patch1000:      1000-fix-manual-resolver-client-connection.patch

BuildRequires:  go >= 1.23.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/coreos/go-semver/semver)
BuildRequires:  go(github.com/coreos/go-systemd/v22/journal)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/gogo/protobuf/gogoproto)
BuildRequires:  go(github.com/golang/protobuf/descriptor)
BuildRequires:  go(github.com/golang/protobuf/proto)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.uber.org/zap)
BuildRequires:  go(go.uber.org/zap/zapcore)
BuildRequires:  go(go.uber.org/zap/zapgrpc)
BuildRequires:  go(go.uber.org/zap/zaptest)
BuildRequires:  go(golang.org/x/sys/unix)
BuildRequires:  go(google.golang.org/genproto/googleapis/api/annotations)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/credentials)
BuildRequires:  go(google.golang.org/grpc/grpclog)
BuildRequires:  go(google.golang.org/grpc/keepalive)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/resolver)
BuildRequires:  go(google.golang.org/grpc/resolver/manual)
BuildRequires:  go(google.golang.org/grpc/serviceconfig)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(sigs.k8s.io/yaml)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(go.etcd.io/etcd/api/v3) = 3.5.21
Provides:       go(go.etcd.io/etcd/client/pkg/v3) = 3.5.21

Requires:       go(github.com/coreos/go-semver/semver)
Requires:       go(github.com/coreos/go-systemd/v22/journal)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/gogo/protobuf/gogoproto)
Requires:       go(github.com/golang/protobuf/descriptor)
Requires:       go(github.com/golang/protobuf/proto)
Requires:       go(go.uber.org/zap)
Requires:       go(go.uber.org/zap/zapcore)
Requires:       go(go.uber.org/zap/zapgrpc)
Requires:       go(golang.org/x/sys/unix)
Requires:       go(google.golang.org/genproto/googleapis/api/annotations)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/credentials)
Requires:       go(google.golang.org/grpc/grpclog)
Requires:       go(google.golang.org/grpc/keepalive)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/resolver)
Requires:       go(google.golang.org/grpc/resolver/manual)
Requires:       go(google.golang.org/grpc/serviceconfig)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(sigs.k8s.io/yaml)

%description
This package contains the etcd v3 protobuf and gRPC API, shared client
helpers, and Go client. The three modules are released from the same
repository and installed together at their respective Go import paths.

%prep -a
# Generated HTTP gateway stubs require grpc-gateway v1; the distro provides
# the incompatible v2 API. The client uses the protobuf/gRPC definitions.
rm -r api/v3/etcdserverpb/gw

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
