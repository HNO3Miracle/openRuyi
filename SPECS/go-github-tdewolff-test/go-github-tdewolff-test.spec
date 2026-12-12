# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           test
%define go_import_path  github.com/tdewolff/test

Name:           go-github-tdewolff-test
Version:        1.0.12
Release:        %autorelease
Summary:        Test is a helper package written in [Go][1]
License:        MIT
URL:            https://github.com/tdewolff/test
#!RemoteAsset:  sha256:43c5d84e0f59a281097ded465eb4a57f2e1f7d39f3d9c4c3dfd666b2151ba525
Source0:        https://github.com/tdewolff/test/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Test [Image: GoDoc]
(http://godoc.org/github.com/tdewolff/test?status.svg)
(http://godoc.org/github.com/tdewolff/test)

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
