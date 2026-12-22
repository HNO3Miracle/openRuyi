# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/alecthomas/kong-hcl

%global go_submodules %{expand:
github.com/alecthomas/kong-hcl 1.0.1+git20260819.98e50d0
github.com/alecthomas/kong-hcl/v2 2.0.0~git20260819.98e50d0
}

# v2 does not compile against the packaged kong, whose Group is a struct.
%global go_test_exclude github.com/alecthomas/kong-hcl/v2

Name:           go-github-alecthomas-kong-hcl
Version:        1.0.1+git20260819.98e50d0
Release:        %autorelease
Summary:        HCL configuration loader for Kong
License:        MIT
URL:            https://github.com/alecthomas/kong-hcl
# Module: github.com/alecthomas/kong-hcl@v1.0.2-0.20211123040201-98e50d023e3b
#!RemoteAsset:  sha256:fbc98f1aad2e3895be561e25ecc4d976569105160da77fd8263a39026770bd0a
Source0:        https://proxy.golang.org/github.com/alecthomas/kong-hcl/@v/v1.0.2-0.20211123040201-98e50d023e3b.zip#/module-0-v1.0.2-0.20211123040201-98e50d023e3b.zip
# Module: github.com/alecthomas/kong-hcl/v2@v2.0.0-20211123040201-98e50d023e3b
#!RemoteAsset:  sha256:71d4d43a5552aa1623d85b82c658cf8c690a35a84e1a3b2962e78c27ca11f3e2
Source1:        https://proxy.golang.org/github.com/alecthomas/kong-hcl/v2/@v/v2.0.0-20211123040201-98e50d023e3b.zip#/module-1-v2.0.0-20211123040201-98e50d023e3b.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/alecthomas/kong)
BuildRequires:  go(github.com/hashicorp/hcl)
BuildRequires:  go(github.com/hashicorp/hcl/v2)
BuildRequires:  go(github.com/hashicorp/hcl/v2/gohcl)
BuildRequires:  go(github.com/hashicorp/hcl/v2/hclparse)
BuildRequires:  go(github.com/hashicorp/hcl/v2/hclsyntax)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/zclconf/go-cty/cty)

Requires:       go(github.com/alecthomas/kong)
Requires:       go(github.com/hashicorp/hcl)
Requires:       go(github.com/hashicorp/hcl/v2)
Requires:       go(github.com/hashicorp/hcl/v2/gohcl)
Requires:       go(github.com/hashicorp/hcl/v2/hclparse)
Requires:       go(github.com/hashicorp/hcl/v2/hclsyntax)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/zclconf/go-cty/cty)

%description
Kong-HCL loads HashiCorp Configuration Language files into command-line
applications built with Kong.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
