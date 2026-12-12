# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/DataDog/dd-sdk-go-testing

%global go_submodules %{expand:
github.com/DataDog/dd-sdk-go-testing 0.0.3
github.com/DataDog/dd-sdk-go-testing/ginkgo 0+git20261213.83985de
}

Name:           go-github-datadog-dd-sdk-go-testing
Version:        0.0.3
Release:        %autorelease
Summary:        Datadog CI visibility SDK for Go tests
License:        Apache-2.0 OR BSD-3-Clause
URL:            https://github.com/DataDog/dd-sdk-go-testing
# Module: github.com/DataDog/dd-sdk-go-testing@v0.0.3
#!RemoteAsset:  sha256:d9acbb1333697f80dad6be4fb7587289e4ea1962f392e535d1132be7b1b1bec4
Source0:        https://proxy.golang.org/github.com/!data!dog/dd-sdk-go-testing/@v/v0.0.3.zip#/module-0-v0.0.3.zip
# Module: github.com/DataDog/dd-sdk-go-testing/ginkgo@v0.0.0-20221108143734-83985de9821f
#!RemoteAsset:  sha256:1cea96e9ac4dafa987bb73c1338266b441f085ffd2c689e2af7b11d2f2d0e70a
Source1:        https://proxy.golang.org/github.com/!data!dog/dd-sdk-go-testing/ginkgo/@v/v0.0.0-20221108143734-83985de9821f.zip#/module-1-v0.0.0-20221108143734-83985de9821f.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  git
BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/mitchellh/go-homedir)
BuildRequires:  go(github.com/onsi/ginkgo/v2)
BuildRequires:  go(github.com/onsi/ginkgo/v2/dsl/reporting)
BuildRequires:  go(github.com/onsi/gomega)
BuildRequires:  go(gopkg.in/DataDog/dd-trace-go.v1/ddtrace)
BuildRequires:  go(gopkg.in/DataDog/dd-trace-go.v1/ddtrace/ext)
BuildRequires:  go(gopkg.in/DataDog/dd-trace-go.v1/ddtrace/mocktracer)
BuildRequires:  go(gopkg.in/DataDog/dd-trace-go.v1/ddtrace/tracer)

Requires:       go(github.com/mitchellh/go-homedir)
Requires:       go(github.com/onsi/ginkgo/v2)
Requires:       go(github.com/onsi/ginkgo/v2/dsl/reporting)
Requires:       go(gopkg.in/DataDog/dd-trace-go.v1/ddtrace)
Requires:       go(gopkg.in/DataDog/dd-trace-go.v1/ddtrace/ext)
Requires:       go(gopkg.in/DataDog/dd-trace-go.v1/ddtrace/tracer)

%description
This SDK instruments Go tests for Datadog CI visibility and propagates test
trace context to instrumented application requests.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/DataDog/dd-sdk-go-testing"
cp -a "module-0/github.com/DataDog/dd-sdk-go-testing@v0.0.3/." "gopath/src/github.com/DataDog/dd-sdk-go-testing/"
install -D -p -m 0644 "module-0/github.com/DataDog/dd-sdk-go-testing@v0.0.3/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/github.com/DataDog/dd-sdk-go-testing@v0.0.3/LICENSE-3rdparty.csv" "licenses/module-0/LICENSE-3rdparty.csv"
install -D -p -m 0644 "module-0/github.com/DataDog/dd-sdk-go-testing@v0.0.3/LICENSE-APACHE" "licenses/module-0/LICENSE-APACHE"
install -D -p -m 0644 "module-0/github.com/DataDog/dd-sdk-go-testing@v0.0.3/LICENSE-BSD3" "licenses/module-0/LICENSE-BSD3"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/DataDog/dd-sdk-go-testing/ginkgo"
cp -a "module-1/github.com/DataDog/dd-sdk-go-testing/ginkgo@v0.0.0-20221108143734-83985de9821f/." "gopath/src/github.com/DataDog/dd-sdk-go-testing/ginkgo/"
install -D -p -m 0644 "module-1/github.com/DataDog/dd-sdk-go-testing/ginkgo@v0.0.0-20221108143734-83985de9821f/LICENSE" "licenses/module-1/LICENSE"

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
# The SDK's tests validate metadata discovered from the current Git checkout.
pushd "gopath/src/%{go_import_path}"
git init -q
git config user.name "OBS Builder"
git config user.email "obs-builder@localhost"
git remote add origin https://github.com/DataDog/dd-sdk-go-testing.git
git add .
git commit -q -m "OBS test source"
popd
# The ginkgo examples need github.com/onsi/ginkgo/example, which is not packaged
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x 'github\.com/DataDog/dd-sdk-go-testing/ginkgo')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
