# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/openshift/build-machinery-go

%global go_submodules %{expand:
github.com/openshift/build-machinery-go 0+git20260817.dc5b280
github.com/openshift/build-machinery-go/commitchecker 0+git20260817.dc5b280
}

Name:           go-github-openshift-build-machinery-go
Version:        0+git20260817.dc5b280
Release:        %autorelease
Summary:        OpenShift build machinery for Go
License:        Apache-2.0
URL:            https://github.com/openshift/build-machinery-go
# Module: github.com/openshift/build-machinery-go@v0.0.0-20250530140348-dc5b2804eeee
#!RemoteAsset:  sha256:5c0a4e579a65826b520daeeb1e2dc84c0e69375f649c25f90b4dceb4cec52c9f
Source0:        https://proxy.golang.org/github.com/openshift/build-machinery-go/@v/v0.0.0-20250530140348-dc5b2804eeee.zip#/module-0-v0.0.0-20250530140348-dc5b2804eeee.zip
# Module: github.com/openshift/build-machinery-go/commitchecker@v0.0.0-20250530140348-dc5b2804eeee
#!RemoteAsset:  sha256:606f1e8435729b805061d918ad7043f445f00e7f8e936172a11e60cbb7f79fb6
Source1:        https://proxy.golang.org/github.com/openshift/build-machinery-go/commitchecker/@v/v0.0.0-20250530140348-dc5b2804eeee.zip#/module-1-v0.0.0-20250530140348-dc5b2804eeee.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.22.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip

BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(k8s.io/apimachinery/pkg/version)
BuildRequires:  go(sigs.k8s.io/yaml)

Requires:       go(k8s.io/apimachinery/pkg/version)
Requires:       go(sigs.k8s.io/yaml)

%description
Build machinery and helper tooling used by OpenShift projects.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/openshift/build-machinery-go"
cp -a "module-0/github.com/openshift/build-machinery-go@v0.0.0-20250530140348-dc5b2804eeee/." "gopath/src/github.com/openshift/build-machinery-go/"
install -D -p -m 0644 "module-0/github.com/openshift/build-machinery-go@v0.0.0-20250530140348-dc5b2804eeee/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/openshift/build-machinery-go/commitchecker"
cp -a "module-1/github.com/openshift/build-machinery-go/commitchecker@v0.0.0-20250530140348-dc5b2804eeee/." "gopath/src/github.com/openshift/build-machinery-go/commitchecker/"
install -D -p -m 0644 "module-1/github.com/openshift/build-machinery-go/commitchecker@v0.0.0-20250530140348-dc5b2804eeee/LICENSE" "licenses/module-1/LICENSE"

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
# These example API types intentionally omit generated DeepCopyObject methods. - HNO3Miracle
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'github\.com/openshift/build-machinery-go/make/examples/multiple-binaries/pkg/apis/.*')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
