# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name nucleo-matcher
%global full_version 0.3.1
%global pkgname nucleo-matcher-0.3

Name:           rust-nucleo-matcher-0.3
Version:        0.3.1
Release:        %autorelease
Summary:        Rust crate "nucleo-matcher"
License:        MPL-2.0
URL:            https://github.com/helix-editor/nucleo
#!RemoteAsset:  sha256:bf33f538733d1a5a3494b836ba913207f14d9d4a1d3cd67030c5061bdd2cac85
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(memchr-2/default) >= 2.5.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/unicode-casefold) = %{version}
Provides:       crate(%{pkgname}/unicode-normalization) = %{version}

%description
Source code for takopackized Rust crate "nucleo-matcher"

%package     -n %{name}+default
Summary:        Plug and play high performance fuzzy matcher - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/unicode-casefold) = %{version}
Requires:       crate(%{pkgname}/unicode-normalization) = %{version}
Requires:       crate(%{pkgname}/unicode-segmentation) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust nucleo-matcher crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+unicode-segmentation
Summary:        Plug and play high performance fuzzy matcher - feature "unicode-segmentation"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(unicode-segmentation-1/default) >= 1.10.0
Provides:       crate(%{pkgname}/unicode-segmentation) = %{version}

%description -n %{name}+unicode-segmentation
This metapackage enables feature "unicode-segmentation" for the Rust nucleo-matcher crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
