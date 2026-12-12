# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           blocks
%define go_import_path  github.com/kataras/blocks

Name:           go-github-kataras-blocks
Version:        0.0.8
Release:        %autorelease
Summary:        Renders HTML pages built from a layout and a content template, on top of the standard html/template
License:        MIT
URL:            https://github.com/kataras/blocks
#!RemoteAsset:  sha256:5e0f9aa7a7bcdcec7f50fc372084be1e5c6696b21c74bede9421d31a125064e2
Source0:        https://github.com/kataras/blocks/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/russross/blackfriday/v2)
BuildRequires:  go(github.com/valyala/bytebufferpool)
BuildRequires:  go(golang.org/x/exp)

Requires:       go(github.com/russross/blackfriday/v2)
Requires:       go(github.com/valyala/bytebufferpool)
Requires:       go(golang.org/x/exp)

%description
Blocks is a view engine for Go, built on html/template
(https://pkg.go.dev/html/template). You write a layout once, write each
page as a plain file, and render any page inside any layout.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
