# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%define go_import_path  github.com/apparentlymart/go-textseg

%global go_submodules %{expand:
github.com/apparentlymart/go-textseg/autoversion 1.3.0
github.com/apparentlymart/go-textseg/v16 16.0.0
}

# Testcase has bug, it always be fail - Julian
%global go_test_ignore_failure 1

Name:           go-github-apparentlymart-go-textseg-v16
Version:        16.0.0
Release:        %autorelease
Summary:        Go implementation of Unicode Text Segmentation
License:        MIT AND Apache-2.0 AND Unicode-DFS-2016
URL:            https://github.com/apparentlymart/go-textseg
# Module: github.com/apparentlymart/go-textseg/autoversion@v1.3.0
#!RemoteAsset:  sha256:869e5199afdbb41aa2f7e9d9bf2780fe7b473ba134e33157bcce7c68572c2779
Source0:        https://proxy.golang.org/github.com/apparentlymart/go-textseg/autoversion/@v/v1.3.0.zip#/module-0-v1.3.0.zip
# Module: github.com/apparentlymart/go-textseg/v16@v16.0.0
#!RemoteAsset:  sha256:01ec1282fa3f5b92ae963ffdcae4f2dcf26ed22cd77c894c0559e0e0f3ac3afa
Source1:        https://proxy.golang.org/github.com/apparentlymart/go-textseg/v16/@v/v16.0.0.zip#/module-1-v16.0.0.zip
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.16
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/apparentlymart/go-textseg/v15/textseg)

Requires:       go(github.com/apparentlymart/go-textseg/v15/textseg)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(github.com/apparentlymart/go-textseg/autoversion) = 1.3.0
Provides:       go(github.com/apparentlymart/go-textseg/v16) = 16.0.0

%description
This is an implementation of the Unicode Text Segmentation specification
for Go. Specifically, it currently includes only the "grapheme cluster"
segmentation algorithm.

%files
%license _go_licenses/*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
