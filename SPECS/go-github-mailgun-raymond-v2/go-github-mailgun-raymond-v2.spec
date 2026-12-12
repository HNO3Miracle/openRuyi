# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           raymond
%define go_import_path  github.com/mailgun/raymond/v2

Name:           go-github-mailgun-raymond-v2
Version:        2.0.48
Release:        %autorelease
Summary:        Provides handlebars evaluation
License:        MIT
URL:            https://github.com/mailgun/raymond
#!RemoteAsset:  sha256:20f59f40b7fbef4071b1983fa0b60a4813e7a724233bdf8ed700e9b7e932085f
Source0:        https://github.com/mailgun/raymond/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(gopkg.in/yaml.v2)

Requires:       go(github.com/sirupsen/logrus)

%description
raymond [Image: Build Status] (https://secure.travis-
ci.org/aymerick/raymond.svg?branch=master) (http://travis-
ci.org/aymerick/raymond) [Image: GoDoc]
(https://godoc.org/github.com/aymerick/raymond?status.svg)
(http://godoc.org/github.com/aymerick/raymond)

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
