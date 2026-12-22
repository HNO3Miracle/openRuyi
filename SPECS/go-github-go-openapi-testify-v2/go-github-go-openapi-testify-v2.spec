# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yihong <yihong.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/go-openapi/testify

%global go_submodules %{expand:
github.com/go-openapi/testify/codegen/v2 2.8.0
github.com/go-openapi/testify/enable/colors/v2 2.8.0
github.com/go-openapi/testify/enable/yaml/v2 2.8.0
github.com/go-openapi/testify/v2 2.8.0
}

# These packages have tests that need go mod init with network access, or a Git
# checkout.
%global go_test_exclude github.com/go-openapi/testify/codegen/v2 github.com/go-openapi/testify/codegen/v2/internal/scanner

Name:           go-github-go-openapi-testify-v2
Version:        2.8.0
Release:        %autorelease
Summary:        Self-contained testify fork used by the go-openapi projects
License:        Apache-2.0
URL:            https://github.com/go-openapi/testify
# Module: github.com/go-openapi/testify/codegen/v2@v2.8.0
#!RemoteAsset:  sha256:2259ae93f9846a3820de1e2e1142a63590df5c2dbfef6e22a92424d47e73db23
Source0:        https://proxy.golang.org/github.com/go-openapi/testify/codegen/v2/@v/v2.8.0.zip#/module-0-v2.8.0.zip
# Module: github.com/go-openapi/testify/enable/colors/v2@v2.8.0
#!RemoteAsset:  sha256:f6e6b666b8f36e055c8f08800248248c5d7d62829c2423c30852a5d50ec0e6b2
Source1:        https://proxy.golang.org/github.com/go-openapi/testify/enable/colors/v2/@v/v2.8.0.zip#/module-1-v2.8.0.zip
# Module: github.com/go-openapi/testify/enable/yaml/v2@v2.8.0
#!RemoteAsset:  sha256:a5e70a4189c68268a07460828ef8c74be4b133a8ee5aa25b00ea7c9bf5abf8c4
Source2:        https://proxy.golang.org/github.com/go-openapi/testify/enable/yaml/v2/@v/v2.8.0.zip#/module-2-v2.8.0.zip
# Module: github.com/go-openapi/testify/v2@v2.8.0
#!RemoteAsset:  sha256:5e0a75713f4998ca45ba997bfeefe3ca2f27e2ca9e754aca33e16beabf131c4f
Source3:        https://proxy.golang.org/github.com/go-openapi/testify/v2/@v/v2.8.0.zip#/module-3-v2.8.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.26.0
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text/cases)
BuildRequires:  go(golang.org/x/text/language)
BuildRequires:  go(golang.org/x/tools/go/ast/astutil)
BuildRequires:  go(golang.org/x/tools/go/packages)
BuildRequires:  go(golang.org/x/tools/imports)

Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text/cases)
Requires:       go(golang.org/x/text/language)
Requires:       go(golang.org/x/tools/go/ast/astutil)
Requires:       go(golang.org/x/tools/go/packages)
Requires:       go(golang.org/x/tools/imports)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/go-openapi/testify/codegen/v2) = 2.8.0

%description
A self-contained fork of stretchr/testify maintained by the go-openapi
project. It provides the assert and require assertion helpers (with spew
and difflib vendored internally) used by the test suites of
go-openapi/errors and go-openapi/strfmt.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
