# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  k8s.io/kube-openapi

%global go_submodules %{expand:
k8s.io/kube-openapi 0+git20260607.aa012df
}

Name:           go-k8s-kube-openapi
Version:        0+git20260607.aa012df
Release:        %autorelease
Summary:        Kubernetes OpenAPI generation support for Go
License:        Apache-2.0
URL:            https://github.com/kubernetes/kube-openapi
# Module: k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af
#!RemoteAsset:  sha256:61e77f0b52fbafdd6183ca2e59c37e765f6e8430e1d3f1509918706aa25ca211
Source0:        https://proxy.golang.org/k8s.io/kube-openapi/@v/v0.0.0-20260520065146-aa012df4f4af.zip#/module-0-v0.0.0-20260520065146-aa012df4f4af.zip
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/kubernetes/kube-openapi/pull/616
Patch0:         0001-Insulate-go-json-experiment-from-stdlib.patch

BuildRequires:  go >= 1.24.0
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/NYTimes/gziphandler)
BuildRequires:  go(github.com/emicklei/go-restful/v3)
BuildRequires:  go(github.com/go-openapi/jsonreference)
BuildRequires:  go(github.com/go-openapi/swag)
BuildRequires:  go(github.com/google/gnostic-models/compiler)
BuildRequires:  go(github.com/google/gnostic-models/openapiv2)
BuildRequires:  go(github.com/google/gnostic-models/openapiv3)
BuildRequires:  go(github.com/google/go-cmp/cmp)
BuildRequires:  go(github.com/google/go-cmp/cmp/cmpopts)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/munnerz/goautoneg)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.yaml.in/yaml/v2)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/tools/go/packages)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(k8s.io/gengo/v2)
BuildRequires:  go(k8s.io/gengo/v2/generator)
BuildRequires:  go(k8s.io/gengo/v2/namer)
BuildRequires:  go(k8s.io/gengo/v2/parser)
BuildRequires:  go(k8s.io/gengo/v2/types)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/utils/net)
BuildRequires:  go(k8s.io/utils/ptr)
BuildRequires:  go(sigs.k8s.io/json)
BuildRequires:  go(sigs.k8s.io/randfill)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6/schema)
BuildRequires:  go(sigs.k8s.io/yaml)

# These directories hold no Go files, so the macro cannot generate them.
Provides:       go(k8s.io/kube-openapi) = 0+git20260607.aa012df

Requires:       go(github.com/NYTimes/gziphandler)
Requires:       go(github.com/emicklei/go-restful/v3)
Requires:       go(github.com/go-openapi/jsonreference)
Requires:       go(github.com/go-openapi/swag)
Requires:       go(github.com/google/gnostic-models/openapiv2)
Requires:       go(github.com/google/gnostic-models/openapiv3)
Requires:       go(github.com/google/go-cmp/cmp)
Requires:       go(github.com/google/go-cmp/cmp/cmpopts)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/munnerz/goautoneg)
Requires:       go(github.com/spf13/pflag)
Requires:       go(go.yaml.in/yaml/v2)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(k8s.io/gengo/v2)
Requires:       go(k8s.io/gengo/v2/generator)
Requires:       go(k8s.io/gengo/v2/namer)
Requires:       go(k8s.io/gengo/v2/types)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/utils/net)
Requires:       go(sigs.k8s.io/json)
Requires:       go(sigs.k8s.io/randfill)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6/schema)

%description
This package provides Kubernetes OpenAPI generation and validation support for Go.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/k8s.io/kube-openapi"
cp -a "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/." "gopath/src/k8s.io/kube-openapi/"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/LICENSE" "licenses/module-0/LICENSE"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/pkg/internal/third_party/go-json-experiment/json/LICENSE" "licenses/module-0/pkg/internal/third_party/go-json-experiment/json/LICENSE"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/pkg/internal/third_party/govalidator/LICENSE" "licenses/module-0/pkg/internal/third_party/govalidator/LICENSE"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/pkg/validation/errors/LICENSE" "licenses/module-0/pkg/validation/errors/LICENSE"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/pkg/validation/spec/LICENSE" "licenses/module-0/pkg/validation/spec/LICENSE"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/pkg/validation/spec/license.go" "licenses/module-0/pkg/validation/spec/license.go"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/pkg/validation/spec/license_test.go" "licenses/module-0/pkg/validation/spec/license_test.go"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/pkg/validation/strfmt/LICENSE" "licenses/module-0/pkg/validation/strfmt/LICENSE"
install -D -p -m 0644 "module-0/k8s.io/kube-openapi@v0.0.0-20260520065146-aa012df4f4af/pkg/validation/validate/LICENSE" "licenses/module-0/pkg/validation/validate/LICENSE"

patch -p1 -d "gopath/src/k8s.io/kube-openapi" < "%{PATCH0}"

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
# OBS currently uses a validator path that rejects the generated OpenAPI v3
# default {} in test/integration with "property S is missing". The
# pkg/validation/spec tests also generate very large randomized OpenAPI
# specimens; GitHub Actions stops the package build while running
# TestGnosticConversionLargeDeterministic. The pkg/generators tests import
# the removed golang.org/x/tools/go/packages/packagestest test helper. Keep
# the rest of %check enabled. The pkg/aggregator and pkg/handler tests read
# fixtures from the nested test/integration module, which the module ZIP omits.
# - HNO3Miracle
%{__go} test %{go_test_flags_default} $(%{__go} list "%{go_import_path}/..." | grep -v -x -E 'k8s\.io/kube-openapi/pkg/aggregator|k8s\.io/kube-openapi/pkg/handler|k8s\.io/kube-openapi/pkg/generators|k8s\.io/kube-openapi/pkg/validation/spec|k8s\.io/kube-openapi/test/integration')

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
