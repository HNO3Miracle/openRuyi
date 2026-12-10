# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/bufbuild/protocompile

%global go_submodules %{expand:
github.com/bufbuild/protocompile 0.14.1
}

Name:           go-github-bufbuild-protocompile
Version:        0.14.1
Release:        %autorelease
Summary:        Protobuf parser and linker engine for Go
License:        Apache-2.0
URL:            https://github.com/bufbuild/protocompile
# Module: github.com/bufbuild/protocompile@v0.14.1
#!RemoteAsset:  sha256:e91f690874eeec2dce2c24b777a79b0569501b4c5014e0360ad746566cf719ef
Source0:        https://proxy.golang.org/github.com/bufbuild/protocompile/@v/v0.14.1.zip#/module-0-v0.14.1.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.21
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sync/semaphore)
BuildRequires:  go(google.golang.org/protobuf/encoding/prototext)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protodesc)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoregistry)
BuildRequires:  go(google.golang.org/protobuf/testing/protocmp)
BuildRequires:  go(google.golang.org/protobuf/types/descriptorpb)
BuildRequires:  go(google.golang.org/protobuf/types/dynamicpb)
BuildRequires:  go(google.golang.org/protobuf/types/gofeaturespb)
BuildRequires:  go(google.golang.org/protobuf/types/known/anypb)
BuildRequires:  go(google.golang.org/protobuf/types/known/apipb)
BuildRequires:  go(google.golang.org/protobuf/types/known/durationpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/emptypb)
BuildRequires:  go(google.golang.org/protobuf/types/known/fieldmaskpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/sourcecontextpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/structpb)
BuildRequires:  go(google.golang.org/protobuf/types/known/timestamppb)
BuildRequires:  go(google.golang.org/protobuf/types/known/typepb)
BuildRequires:  go(google.golang.org/protobuf/types/known/wrapperspb)
BuildRequires:  go(google.golang.org/protobuf/types/pluginpb)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(github.com/google/go-cmp/cmp/cmpopts)
Requires:       go(github.com/stretchr/testify/require)
Requires:       go(golang.org/x/sync/semaphore)
Requires:       go(google.golang.org/protobuf/encoding/prototext)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protodesc)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/reflect/protoregistry)
Requires:       go(google.golang.org/protobuf/testing/protocmp)
Requires:       go(google.golang.org/protobuf/types/descriptorpb)
Requires:       go(google.golang.org/protobuf/types/dynamicpb)
Requires:       go(google.golang.org/protobuf/types/gofeaturespb)
Requires:       go(google.golang.org/protobuf/types/known/anypb)
Requires:       go(google.golang.org/protobuf/types/known/apipb)
Requires:       go(google.golang.org/protobuf/types/known/durationpb)
Requires:       go(google.golang.org/protobuf/types/known/emptypb)
Requires:       go(google.golang.org/protobuf/types/known/fieldmaskpb)
Requires:       go(google.golang.org/protobuf/types/known/sourcecontextpb)
Requires:       go(google.golang.org/protobuf/types/known/structpb)
Requires:       go(google.golang.org/protobuf/types/known/timestamppb)
Requires:       go(google.golang.org/protobuf/types/known/typepb)
Requires:       go(google.golang.org/protobuf/types/known/wrapperspb)
Requires:       go(google.golang.org/protobuf/types/pluginpb)

%description
protocompile provides a parser, linker, and compiler for Protocol Buffer
source files.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/bufbuild/protocompile"
cp -a "module-0/github.com/bufbuild/protocompile@v0.14.1/." "gopath/src/github.com/bufbuild/protocompile/"
install -D -p -m 0644 "module-0/github.com/bufbuild/protocompile@v0.14.1/LICENSE" "licenses/module-0/LICENSE"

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
# internal/tools is only used by upstream generate/lint targets, and
# internal/benchmarks depends on the predecessor parser for comparisons.
# linker tests require upstream's generated ../.tmp/cache/protoc/27.0/bin/protoc
# from `make protoc`; the remaining packages still run their normal Go tests.
# - HNO3Miracle
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/bufbuild/protocompile/internal/tools|github\.com/bufbuild/protocompile/internal/benchmarks|github\.com/bufbuild/protocompile/linker|github\.com/bufbuild/protocompile/parser')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
