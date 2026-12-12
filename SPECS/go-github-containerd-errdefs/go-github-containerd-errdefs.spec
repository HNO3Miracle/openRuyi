# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/containerd/errdefs

%global go_submodules %{expand:
github.com/containerd/errdefs 1.0.0
github.com/containerd/errdefs/pkg 0.3.0
}

Name:           go-github-containerd-errdefs
Version:        1.0.0
Release:        %autorelease
Summary:        Common definition and library of errors used by containerd
License:        Apache-2.0
URL:            https://github.com/containerd/errdefs
# Module: github.com/containerd/errdefs@v1.0.0
#!RemoteAsset:  sha256:b4ef42c38d00f2c81cf3e69646549b7f5dc8fb72de9402d7b391963dc0ac9162
Source0:        https://proxy.golang.org/github.com/containerd/errdefs/@v/v1.0.0.zip#/module-0-v1.0.0.zip
# Module: github.com/containerd/errdefs/pkg@v0.3.0
#!RemoteAsset:  sha256:593bf56f1991517e493510815d8fc6d344b8550fbfb3de56812f015096aab24f
Source1:        https://proxy.golang.org/github.com/containerd/errdefs/pkg/@v/v0.3.0.zip#/module-1-v0.3.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.22
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/containerd/typeurl/v2)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc/status)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/status)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/protoadapt)
BuildRequires:  go(google.golang.org/protobuf/types/known/anypb)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(github.com/containerd/errdefs/pkg) = 0.3.0

Requires:       go(github.com/containerd/typeurl/v2)
Requires:       go(google.golang.org/genproto/googleapis/rpc/status)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/status)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/protoadapt)
Requires:       go(google.golang.org/protobuf/types/known/anypb)

%description
A Go package for defining and checking common containerd errors. It also
provides the independently versioned HTTP and gRPC translation helpers under
github.com/containerd/errdefs/pkg.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/containerd/errdefs"
cp -a "module-0/github.com/containerd/errdefs@v1.0.0/." "gopath/src/github.com/containerd/errdefs/"
install -D -p -m 0644 "module-0/github.com/containerd/errdefs@v1.0.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/containerd/errdefs/pkg"
cp -a "module-1/github.com/containerd/errdefs/pkg@v0.3.0/." "gopath/src/github.com/containerd/errdefs/pkg/"
install -D -p -m 0644 "module-1/github.com/containerd/errdefs/pkg@v0.3.0/LICENSE" "licenses/module-1/LICENSE"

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
